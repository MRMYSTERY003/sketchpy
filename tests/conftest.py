"""Shared pytest fixtures for testing."""
import tempfile
import shutil
import os
from pathlib import Path
from unittest.mock import Mock, patch
import pytest


@pytest.fixture
def temp_dir():
    """Create a temporary directory for test files."""
    temp_dir = tempfile.mkdtemp()
    yield Path(temp_dir)
    shutil.rmtree(temp_dir)


@pytest.fixture
def temp_file(temp_dir):
    """Create a temporary file in the temp directory."""
    temp_file_path = temp_dir / "test_file.txt"
    temp_file_path.write_text("test content")
    return temp_file_path


@pytest.fixture
def sample_image_path(temp_dir):
    """Create a sample image file path for testing."""
    image_path = temp_dir / "sample_image.jpg"
    # Note: This creates a placeholder path, tests should mock actual image operations
    return str(image_path)


@pytest.fixture
def mock_turtle():
    """Mock turtle module for testing drawing operations."""
    try:
        with patch('turtle.Turtle') as mock_turtle:
            mock_instance = Mock()
            mock_turtle.return_value = mock_instance
            yield mock_instance
    except ImportError:
        # Handle cases where tkinter/turtle is not available (e.g., headless environments)
        mock_instance = Mock()
        yield mock_instance


@pytest.fixture
def mock_cv2():
    """Mock OpenCV operations."""
    with patch('cv2.imread') as mock_imread, \
         patch('cv2.imwrite') as mock_imwrite, \
         patch('cv2.cvtColor') as mock_cvtcolor:
        yield {
            'imread': mock_imread,
            'imwrite': mock_imwrite,
            'cvtColor': mock_cvtcolor
        }


@pytest.fixture
def mock_requests():
    """Mock requests for network operations."""
    with patch('requests.get') as mock_get, \
         patch('requests.post') as mock_post:
        mock_response = Mock()
        mock_response.status_code = 200
        mock_response.json.return_value = {"status": "success"}
        mock_response.text = "mock response"
        mock_get.return_value = mock_response
        mock_post.return_value = mock_response
        yield {
            'get': mock_get,
            'post': mock_post,
            'response': mock_response
        }


@pytest.fixture
def mock_file_operations():
    """Mock file system operations."""
    with patch('builtins.open', create=True) as mock_open, \
         patch('os.path.exists') as mock_exists, \
         patch('os.makedirs') as mock_makedirs:
        mock_exists.return_value = True
        yield {
            'open': mock_open,
            'exists': mock_exists,
            'makedirs': mock_makedirs
        }


@pytest.fixture
def mock_config():
    """Provide mock configuration for tests."""
    return {
        'default_scale': 1.0,
        'default_intensity': 200,
        'default_blur': 51,
        'default_speed': 5,
        'save_screenshots': False,
        'retain_window': True
    }


@pytest.fixture
def sample_coordinates():
    """Provide sample coordinate data for testing."""
    return [
        [[10, 20], [30, 40], [50, 60]],
        [[100, 200], [300, 400]],
        [[70, 80], [90, 100], [110, 120], [130, 140]]
    ]


@pytest.fixture
def sample_svg_data():
    """Provide sample SVG data for testing."""
    return """<svg xmlns="http://www.w3.org/2000/svg" width="100" height="100">
        <path d="M 10 10 L 90 90" stroke="black" fill="none"/>
    </svg>"""


@pytest.fixture
def mock_multiprocessing():
    """Mock multiprocessing operations."""
    with patch('multiprocessing.Pool') as mock_pool:
        mock_pool_instance = Mock()
        mock_pool.return_value.__enter__.return_value = mock_pool_instance
        mock_pool_instance.map.return_value = ["processed_data"]
        yield mock_pool_instance


@pytest.fixture(autouse=True)
def cleanup_test_files():
    """Automatically cleanup test files after each test."""
    yield
    # Cleanup any test files that might have been created
    test_files = [
        "test_output.jpg",
        "test_screenshot.png",
        "source.jpg",
        "data.npy"
    ]
    for file in test_files:
        if os.path.exists(file):
            os.remove(file)


@pytest.fixture
def mock_torch():
    """Mock PyTorch operations for AI functionality."""
    with patch('torch.load') as mock_load, \
         patch('torch.save') as mock_save:
        mock_model = Mock()
        mock_load.return_value = mock_model
        yield {
            'load': mock_load,
            'save': mock_save,
            'model': mock_model
        }


@pytest.fixture
def environment_vars():
    """Mock environment variables for testing."""
    test_env_vars = {
        'HOME': '/tmp/test_home',
        'USER': 'test_user',
        'PYTHONPATH': '/test/python/path'
    }
    
    with patch.dict(os.environ, test_env_vars):
        yield test_env_vars