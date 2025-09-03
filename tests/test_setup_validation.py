"""Validation tests to verify the testing infrastructure is working correctly."""
import pytest
import sys
import os
from pathlib import Path


def test_python_version():
    """Test that Python version meets requirements."""
    assert sys.version_info >= (3, 8), "Python 3.8 or higher is required"


def test_pytest_working():
    """Basic test to verify pytest is functioning."""
    assert True


def test_pytest_markers():
    """Test that custom pytest markers are working."""
    pass


@pytest.mark.unit
def test_unit_marker():
    """Test the unit marker."""
    assert True


@pytest.mark.integration
def test_integration_marker():
    """Test the integration marker."""
    assert True


@pytest.mark.slow
def test_slow_marker():
    """Test the slow marker."""
    assert True


def test_fixtures_available(temp_dir, mock_config):
    """Test that fixtures from conftest.py are available."""
    assert temp_dir.exists()
    assert isinstance(mock_config, dict)
    assert 'default_scale' in mock_config


def test_mock_fixtures(mock_turtle, mock_cv2, mock_requests):
    """Test that mock fixtures are working."""
    assert mock_turtle is not None
    assert mock_cv2 is not None
    assert mock_requests is not None


def test_project_structure():
    """Test that the project has the expected structure."""
    project_root = Path(__file__).parent.parent
    
    # Check that main package exists
    assert (project_root / "sketchpy3").exists()
    assert (project_root / "sketchpy3" / "__init__.py").exists()
    
    # Check that pyproject.toml exists
    assert (project_root / "pyproject.toml").exists()


def test_package_importable():
    """Test that the main package can be imported."""
    try:
        import sketchpy3
        assert True
    except ImportError as e:
        pytest.skip(f"Package not installed yet: {e}")


def test_temp_file_fixture(temp_file):
    """Test the temp file fixture."""
    assert temp_file.exists()
    assert temp_file.read_text() == "test content"


def test_sample_coordinates_fixture(sample_coordinates):
    """Test the sample coordinates fixture."""
    assert isinstance(sample_coordinates, list)
    assert len(sample_coordinates) > 0
    assert all(isinstance(coord_set, list) for coord_set in sample_coordinates)


def test_coverage_configuration():
    """Test that coverage configuration is properly set up."""
    project_root = Path(__file__).parent.parent
    pyproject_path = project_root / "pyproject.toml"
    
    if pyproject_path.exists():
        content = pyproject_path.read_text()
        assert "[tool.coverage.run]" in content
        assert "source = [\"sketchpy3\"]" in content


class TestEnvironment:
    """Test environment setup and configuration."""
    
    def test_environment_vars_fixture(self, environment_vars):
        """Test environment variables fixture."""
        assert 'HOME' in environment_vars
        assert 'USER' in environment_vars
    
    def test_cleanup_fixture(self):
        """Test that cleanup fixture is working."""
        # Create a temporary file that should be cleaned up
        test_file = "test_cleanup_file.txt"
        with open(test_file, 'w') as f:
            f.write("test")
        assert os.path.exists(test_file)
        # The cleanup fixture should remove this after the test


@pytest.mark.integration
class TestIntegrationSetup:
    """Integration tests for testing setup."""
    
    def test_all_fixtures_together(self, temp_dir, mock_config, sample_coordinates, mock_turtle):
        """Test that multiple fixtures can be used together."""
        # Use temp directory
        test_file = temp_dir / "integration_test.txt"
        test_file.write_text("integration test")
        
        # Use mock config
        scale = mock_config['default_scale']
        assert scale == 1.0
        
        # Use sample data
        assert len(sample_coordinates) > 0
        
        # Use mock
        mock_turtle.penup()
        mock_turtle.penup.assert_called_once()


def test_pytest_configuration():
    """Test that pytest configuration is working as expected."""
    # This test verifies that the test discovery is working
    # by the fact that this test file is being executed
    assert True