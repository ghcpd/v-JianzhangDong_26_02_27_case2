import yaml

def load_config_from_yaml(yaml_string):
    data = yaml.safe_load(yaml_string)
    return data