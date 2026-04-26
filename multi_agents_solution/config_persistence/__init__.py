from multi_agents_solution.config_persistence.implementation import ConfigPersistence

shared_config_persistence = ConfigPersistence()

try:
    shared_config_persistence.load()
except FileNotFoundError:
    pass
