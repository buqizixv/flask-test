"""View setup/teardown and XHR test client."""

import json

from flask import template_rendered


class XHRTestClient:
    """
    Test client wrapper that sends requests as XMLHttpRequests with JSON data.

    Wraps a Flask test client, automatically setting the
    ``X-Requested-With: XMLHttpRequest`` header and serialising ``data``
    keyword arguments as JSON.

    Usage::

        client = XHRTestClient(app.test_client())
        response = client.post('/api/tags', data={'name': 'python'})
    """

    def __init__(self, client):
        self._client = client

    def open(self, *args, **kwargs):
        if 'data' in kwargs:
            kwargs['data'] = json.dumps(kwargs['data'])
        kwargs['content_type'] = 'application/json'
        kwargs['headers'] = [
            ('X-Requested-With', 'XMLHttpRequest'),
        ]
        return self._client.open(*args, **kwargs)

    def get(self, *args, **kwargs):
        kwargs.setdefault('method', 'GET')
        return self.open(*args, **kwargs)

    def post(self, *args, **kwargs):
        kwargs.setdefault('method', 'POST')
        return self.open(*args, **kwargs)

    def put(self, *args, **kwargs):
        kwargs.setdefault('method', 'PUT')
        return self.open(*args, **kwargs)

    def patch(self, *args, **kwargs):
        kwargs.setdefault('method', 'PATCH')
        return self.open(*args, **kwargs)

    def delete(self, *args, **kwargs):
        kwargs.setdefault('method', 'DELETE')
        return self.open(*args, **kwargs)

    def head(self, *args, **kwargs):
        kwargs.setdefault('method', 'HEAD')
        return self.open(*args, **kwargs)

    def options(self, *args, **kwargs):
        kwargs.setdefault('method', 'OPTIONS')
        return self.open(*args, **kwargs)

    def session_transaction(self):
        """Delegate to the underlying client's session_transaction."""
        return self._client.session_transaction()


class ViewSetup:
    """Sets up the test client, XHR client, request context, and template capture."""

    def setup(self, obj, app):
        raw_client = app.test_client()
        obj.client = raw_client
        obj.xhr_client = XHRTestClient(raw_client)
        obj._ctx = app.test_request_context()
        obj._ctx.push()

        obj.templates = []
        template_rendered.connect(obj._add_template)

    def teardown(self, obj):
        template_rendered.disconnect(obj._add_template)
        obj.templates = []
        obj.client = None
        obj.xhr_client = None
        if obj._ctx is not None:
            obj._ctx.pop()
            obj._ctx = None
