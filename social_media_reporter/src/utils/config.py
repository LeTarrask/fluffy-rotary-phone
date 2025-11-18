# social_media_reporter/src/utils/config.py
import yaml
import os

CONFIG_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', 'config'))

def _load_yaml(file_path):
    try:
        with open(file_path, 'r') as f:
            return yaml.safe_load(f)
    except FileNotFoundError:
        print(f"Warning: Configuration file not found at {file_path}")
        return None
    except Exception as e:
        print(f"Error loading YAML file at {file_path}: {e}")
        return None

def load_brands():
    return _load_yaml(os.path.join(CONFIG_DIR, 'brands.yaml'))

def load_competitors():
    return _load_yaml(os.path.join(CONFIG_DIR, 'competitors.yaml'))

def load_api_credentials():
    return _load_yaml(os.path.join(CONFIG_DIR, 'api_credentials.yaml'))
