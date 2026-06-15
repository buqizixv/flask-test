"""HTTP response assertion helpers."""


class AssertionMixin:
    """Mixin providing HTTP response assertion methods."""

    def assert_status(self, response, status_code):
        """
        Helper method to check matching response status.

        :param response: Flask response
        :param status_code: response status code (e.g. 200)
        """
        assert response.status_code == status_code

    def assert_redirects(self, response, location):
        """
        Checks if response is an HTTP redirect to the given location.

        :param response: Flask response
        :param location: relative URL (i.e. without **http://localhost**)
        """
        assert response.status_code in (301, 302)
        assert response.location == "http://localhost" + location

    def assert200(self, response):
        """
        Checks if response status code is 200.

        :param response: Flask response
        """
        self.assert_status(response, 200)

    def assert201(self, response):
        """
        Checks if response status code is 201.

        :param response: Flask response
        """
        self.assert_status(response, 201)

    def assert204(self, response):
        """
        Checks if response status code is 204.

        :param response: Flask response
        """
        self.assert_status(response, 204)

    def assert400(self, response):
        """
        Checks if response status code is 400.

        :param response: Flask response
        """
        self.assert_status(response, 400)

    def assert401(self, response):
        """
        Checks if response status code is 401.

        :param response: Flask response
        """
        self.assert_status(response, 401)

    def assert403(self, response):
        """
        Checks if response status code is 403.

        :param response: Flask response
        """
        self.assert_status(response, 403)

    def assert404(self, response):
        """
        Checks if response status code is 404.

        :param response: Flask response
        """
        self.assert_status(response, 404)

    def assert405(self, response):
        """
        Checks if response status code is 405.

        :param response: Flask response
        """
        self.assert_status(response, 405)

    def assert_flash_message(self, expected_category, expected_message):
        """
        Checks that given flash message was added in given category.

        :param expected_category: Flash message category string
        :param expected_message: message that should have been added to the
            flash messages stack
        """
        with self.client.session_transaction() as session:
            messages = session['_flashes']
            assert len(messages) == 1
            category, message = messages[0]
            assert category == expected_category
            assert message == expected_message
