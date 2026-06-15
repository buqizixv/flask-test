"""Authentication test helpers."""

from flask import url_for


class AuthMixin:
    """Mixin providing authentication-related test helpers."""

    def create_or_get_user(self):
        """
        Create a user and save it to database.

        :returns: the created user
        """
        pass

    def login(self, user=None):
        """
        Log in the user returned by :meth:`create_user`.

        :returns: the logged in user
        """
        if user is None:
            user = self.create_or_get_user()
        for client in (self.client, self.xhr_client):
            with client.session_transaction() as s:
                s['user_id'] = user.id
        return user

    def logout(self, user=None):
        """Log out the current user."""
        for client in (self.client, self.xhr_client):
            with client.session_transaction() as s:
                s['user_id'] = None

    def requires_login(self):
        """Return a context manager that asserts the view requires login."""
        from .base import requires_login
        return requires_login()

    def get_page(self):
        """Fetch the page for the configured view."""
        return self.client.get(url_for(self.view))
