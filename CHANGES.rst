Changelog
---------

Here you can see the full list of changes between each Flask-Test release.


0.2.0 (2026-06-15)
^^^^^^^^^^^^^^^^^^

- **Python 3 only**: dropped Python 2 support; requires Python >= 3.9.
- Replaced ``flask.ext.*`` imports with modern ``flask_login`` /
  ``flask_sqlalchemy`` direct imports.
- Replaced ``werkzeug.cached_property`` with ``functools.cached_property``.
- Removed explicit ``object`` inheritance from all classes.
- Split ``TestCase`` into focused mixins: ``AssertionMixin``, ``AuthMixin``,
  ``TemplateMixin``.  ``TestCase`` now inherits all three for backward
  compatibility.
- Refactored ``xhr_test_client`` from a function-patching pattern into
  the ``XHRTestClient`` class (composition-based).
- Replaced ``flexmock`` dependency with :mod:`unittest.mock`
  (``validates_form`` context manager).
- Migrated packaging from ``setup.py`` to ``pyproject.toml``
  (PEP 621).
- Replaced Travis CI with GitHub Actions; tests now run on Python
  3.9 – 3.12.
- Updated dependency floors: Flask >= 2.0, SQLAlchemy >= 1.4.
- Fixed ``db.session.close_all()`` for SQLAlchemy >= 2.0 compatibility.


0.1.6 (2017-07-12)
^^^^^^^^^^^^^^^^^^

- Update SQLAlchemy requirement


0.1.5 (2013-10-14)
^^^^^^^^^^^^^^^^^^

- Fixed 'Popped wrong request context' handling


0.1.4 (2013-10-14)
^^^^^^^^^^^^^^^^^^

- Handled 'Popped wrong request context' error


0.1.3 (2013-02-16)
^^^^^^^^^^^^^^^^^^

- Added API documentation


0.1.2 (2013-02-04)
^^^^^^^^^^^^^^^^^^

- Fixed MANIFEST.in


0.1.1 (2013-02-04)
^^^^^^^^^^^^^^^^^^

- added assert_flash_message


0.1 (2013-01-30)
^^^^^^^^^^^^^^^^

- Initial public release
