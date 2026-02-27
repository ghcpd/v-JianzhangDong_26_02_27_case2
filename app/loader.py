import yaml

def load_config_from_yaml(yaml_string):
    # Use safe_load to avoid arbitrary object instantiation.
    data = yaml.safe_load(yaml_string)
    return data