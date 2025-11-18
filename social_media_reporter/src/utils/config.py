# social_media_reporter/src/utils/config.py
import yaml
import os

# Define the absolute path to the config directory
CONFIG_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', 'config'))

def _load_yaml(filename):
    """Helper function to load a YAML file from the config directory."""
    filepath = os.path.join(CONFIG_DIR, filename)
    try:
        with open(filepath, 'r') as f:
            return yaml.safe_load(f)
    except FileNotFoundError:
        print(f"Error: Configuration file not found at {filepath}")
        return None
    except yaml.YAMLError as e:
        print(f"Error parsing YAML file {filepath}: {e}")
        return None

def load_brands():
    """Loads the brand configurations from brands.yaml."""
    return _load_yaml('brands.yaml')

def load_competitors():
    """Loads the competitor configurations from competitors.yaml."""
    return _load_yaml('competitors.yaml')

def load_api_credentials():
    """Loads the API credentials from api_credentials.yaml."""
    return _load_yaml('api_credentials.yaml')

if __name__ == '__main__':
    # For testing purposes
    brands = load_brands()
    competitors = load_competitors()
    api_creds = load_api_credentials()

    print("--- Brands ---")
    print(brands)
    print("\n--- Competitors ---")
    print(competitors)
    print("\n--- API Credentials ---")
    print(api_creds)
