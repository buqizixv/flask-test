"""Core test case and setup delegators."""

from contextlib import contextmanager
from functools import cached_property
from unittest.mock import patch

from flask import json

from .assertions import AssertionMixin
from .auth import AuthMixin
from .templates import ContextVariableDoesNotExist, TemplateMixin
from .view import ViewSetup
from .database import DatabaseSetup


# Re-export for backward compatibility
__all__ = [
    'ApplicationSetup',
    'AssertionMixin',
    'AuthMixin',
    'ContextVariableDoesNotExist',
    'JsonResponseMixin',
    'TemplateMixin',
    'TestCase',
    'requires_login',
    'validates_form',
]


class ApplicationSetup:
    """Setup delegator that pushes the Flask application context."""

    def setup(self, obj, app, *args, **kwargs):
        obj.app = app
        obj.app.response_class = _make_test_response(obj.app.response_class)
        obj._app_context = obj.app.app_context()
        obj._app_context.push()

    def teardown(self, obj):
        if getattr(obj, '_app_context', None) is not None:
            obj._app_context.pop()
            obj._app_context = None
        obj.app = None


class TestCase(AssertionMixin, AuthMixin, TemplateMixin):
    """
    Base TestCase, all your Flask test cases should inherit this class.

    Combines :class:`AssertionMixin`, :class:`AuthMixin`, and
    :class:`TemplateMixin` into a single convenient base class.
    """
    teardown_delete_data = True
    template = None
    view = None
    url = None
    setup_level = 'method'
    setup_delegators = [ApplicationSetup(), ViewSetup(), DatabaseSetup()]

    @property
    def db(self):
        return self.app.extensions['sqlalchemy'].db

    @classmethod
    def create_app(cls):
        """
        Create your Flask app here.
        """
        raise NotImplementedError

    def after_create_app(self):
        pass

    @classmethod
    def before_class_setup(cls):
        """Simple template method that is invoked before setup_class is
        called."""
        pass

    @classmethod
    def after_class_setup(cls):
        """Simple template method that is invoked after setup_class is
        called."""
        pass

    @classmethod
    def before_class_teardown(cls):
        """Simple template method that is invoked before teardown_class is
        called."""
        pass

    @classmethod
    def after_class_teardown(cls):
        """Simple template method that is invoked after teardown_class is
        called."""
        pass

    def before_method_setup(self, method):
        """Simple template method that is invoked before setup_method is
        called."""
        pass

    def after_method_setup(self, method):
        """Simple template method that is invoked after setup_method is
        called."""
        pass

    def before_method_teardown(self, method):
        """Simple template method that is invoked before teardown_method is
        called."""
        pass

    def after_method_teardown(self, method):
        """Simple template method that is invoked after teardown_method is
        called."""
        pass

    @classmethod
    def setup_class(cls):
        """
        Setup this test case when using class level setup.
        """
        if cls.setup_level == 'class':
            cls.before_class_setup()
            app = cls.create_app()
            for setup_delegator in cls.setup_delegators:
                setup_delegator.setup(cls, app)
            cls.after_class_setup()

    @classmethod
    def teardown_class(cls):
        """
        Teardown this test case when using class level setup.
        """
        if cls.setup_level == 'class':
            cls.before_class_teardown()
            for setup_delegator in reversed(cls.setup_delegators):
                setup_delegator.teardown(cls)
            cls.after_class_teardown()

    def setup_method(self, method):
        """
        Setup this test case when using method level setup.
        """
        if self.setup_level == 'method':
            self.before_method_setup(method)
            app = self.create_app()
            for setup_delegator in self.setup_delegators:
                setup_delegator.setup(self, app)
            self.after_method_setup(method)

    def teardown_method(self, method):
        """
        Teardown this test case when using method level setup.
        """
        if self.setup_level == 'method':
            self.before_method_teardown(method)
            for setup_delegator in reversed(self.setup_delegators):
                setup_delegator.teardown(self)
            self.after_method_teardown(method)


class JsonResponseMixin:
    """
    Mixin that adds a ``json`` cached property to a response class,
    providing automatic JSON decoding of the response body.
    """
    @cached_property
    def json(self):
        return json.loads(self.data)


def _make_test_response(response_class):
    """
    Extends the app response by patching the response class to
    include a ``json`` attribute for quickly getting the response body
    parsed as JSON.
    """
    class TestResponse(response_class, JsonResponseMixin):
        pass

    return TestResponse


@contextmanager
def requires_login():
    """
    Context manager that asserts the enclosed view access triggers
    Flask-Login's ``user_unauthorized`` signal.

    Usage::

        with self.requires_login():
            self.client.get('/protected')
    """
    try:
        from flask_login import user_unauthorized
    except ImportError:
        raise ImportError(
            "flask-login is required for requires_login(). "
            "Install it with: pip install flask-login"
        )

    user_unauthorized_signals = []

    def _on(sender):
        user_unauthorized_signals.append(sender)

    user_unauthorized.connect(_on)
    try:
        yield
    finally:
        user_unauthorized.disconnect(_on)
        assert user_unauthorized_signals, "The view does not require login."


@contextmanager
def validates_form(form):
    """
    Context manager that asserts ``form.validate()`` is called exactly once
    during the enclosed block.

    Replaces the old flexmock-based implementation with :mod:`unittest.mock`.

    Usage::

        with validates_form(MyForm):
            self.client.post('/submit', data={...})
    """
    with patch.object(form, 'validate', wraps=form.validate) as mock_validate:
        yield
        mock_validate.assert_called_once()
