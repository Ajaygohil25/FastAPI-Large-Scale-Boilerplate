import pytest
from fastapi.security import OAuth2PasswordRequestForm
from app.security.auth.oauth2 import OAuth2EmailRequestForm


class TestOAuth2EmailRequestForm:
    """Test cases for OAuth2EmailRequestForm class."""

    def test_valid_email_and_password_form(self):
        """Test OAuth2EmailRequestForm with valid email and password."""
        # Given
        email = "test@example.com"
        password = "test_password123"
        
        # When
        form = OAuth2EmailRequestForm(
            email=email,
            password=password
        )
        
        # Then
        assert form.username == email
        assert form.password == password
        assert form.email == email
        assert form.scope == ""
        assert form.client_id is None
        assert form.client_secret is None

    def test_form_with_all_optional_parameters(self):
        """Test OAuth2EmailRequestForm with all optional parameters provided."""
        # Given
        email = "admin@example.com"
        password = "admin_password"
        scope = "read write"
        client_id = "test_client_123"
        client_secret = "secret_abc123"
        
        # When
        form = OAuth2EmailRequestForm(
            email=email,
            password=password,
            scope=scope,
            client_id=client_id,
            client_secret=client_secret
        )
        
        # Then
        assert form.username == email
        assert form.password == password
        assert form.email == email
        assert form.scope == scope
        assert form.client_id == client_id
        assert form.client_secret == client_secret

    def test_empty_string_email_parameter(self):
        """Test OAuth2EmailRequestForm with empty email string."""
        # Given
        email = ""
        password = "test_password"
        
        # When
        form = OAuth2EmailRequestForm(
            email=email,
            password=password
        )
        
        # Then
        assert form.username == ""
        assert form.email == ""
        assert form.password == password

    def test_empty_string_password_parameter(self):
        """Test OAuth2EmailRequestForm with empty password string."""
        # Given
        email = "test@example.com"
        password = ""
        
        # When
        form = OAuth2EmailRequestForm(
            email=email,
            password=password
        )
        
        # Then
        assert form.username == email
        assert form.email == email
        assert form.password == ""

    def test_none_values_for_optional_fields(self):
        """Test OAuth2EmailRequestForm with None values for optional fields."""
        # Given
        email = "user@example.com"
        password = "password123"
        scope = None
        client_id = None
        client_secret = None
        
        # When
        form = OAuth2EmailRequestForm(
            email=email,
            password=password,
            scope=scope,
            client_id=client_id,
            client_secret=client_secret
        )
        
        # Then
        assert form.username == email
        assert form.email == email
        assert form.password == password
        assert form.scope is None
        assert form.client_id is None
        assert form.client_secret is None

    def test_form_inherits_from_oauth2_password_request_form(self):
        """Test that OAuth2EmailRequestForm properly inherits from OAuth2PasswordRequestForm."""
        # Given
        email = "inherit@example.com"
        password = "inherit_pass"
        
        # When
        form = OAuth2EmailRequestForm(
            email=email,
            password=password
        )
        
        # Then
        assert isinstance(form, OAuth2PasswordRequestForm)
        assert isinstance(form, OAuth2EmailRequestForm)

    def test_email_attribute_stored_correctly(self):
        """Test that email attribute is stored correctly in the form."""
        # Given
        email = "store@example.com"
        password = "store_password"
        
        # When
        form = OAuth2EmailRequestForm(
            email=email,
            password=password
        )
        
        # Then
        assert hasattr(form, 'email')
        assert form.email == email
        assert form.email == form.username

    def test_username_mapped_to_email_correctly(self):
        """Test that username is correctly mapped to email value."""
        # Given
        email = "mapping@example.com"
        password = "mapping_password"
        
        # When
        form = OAuth2EmailRequestForm(
            email=email,
            password=password
        )
        
        # Then
        # The username should be set to the email value as per the parent class constructor
        assert form.username == email
        assert form.username == form.email
        # Verify that both attributes point to the same value
        assert id(form.username) != id(form.email)  # Different objects but same value
        assert form.username is not form.email  # Different object references
