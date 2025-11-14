import os
import pytest
from unittest.mock import patch
from pytest_notebook.nb_regression import NBRegressionFixture

@pytest.mark.notebook
def test_authentication_notebook(nb_regression: NBRegressionFixture):
    """
    Tests the Authentication.ipynb notebook to ensure it runs without errors.
    """
    with patch.dict(os.environ, {"GOOGLE_API_KEY": "mock_api_key"}):
        nb_regression.check("quickstarts/Authentication.ipynb")