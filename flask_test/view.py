from flask import json, template_rendered
from flask.testing import FlaskClient


class XhrClient(FlaskClient):
    """Test client that issues ``XMLHttpRequest`` calls with JSON payloads.

    Any ``data`` keyword argument is serialized to JSON, the request is sent
    with an ``application/json`` content type and the ``X-Requested-With``
    header set, mimicking a browser-issued AJAX request.
    """

    def open(self, *args, **kwargs):
        if 'data' in kwargs:
            kwargs['data'] = json.dumps(kwargs['data'])
        kwargs['content_type'] = 'application/json'
        headers = kwargs.setdefault('headers', {})
        if isinstance(headers, dict):
            headers['X-Requested-With'] = 'XMLHttpRequest'
        else:
            headers = list(headers)
            headers.append(('X-Requested-With', 'XMLHttpRequest'))
            kwargs['headers'] = headers
        return super().open(*args, **kwargs)


class ViewSetup:
    def setup(self, obj, app):
        obj.client = app.test_client()
        obj.xhr_client = XhrClient(app, app.response_class, use_cookies=True)
        obj._ctx = app.test_request_context()
        obj._ctx.push()

        obj.templates = []
        template_rendered.connect(obj._add_template)

    def teardown(self, obj):
        obj.client = None
        obj.xhr_client = None
        obj._ctx.pop()
        obj._ctx = None
        template_rendered.disconnect(obj._add_template)
