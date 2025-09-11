"""
Python implementation of a gen_server-like state manager.
This module provides a simple key-value store with methods similar to Erlang's gen_server.
"""

import threading
import time


class StateManager:
    """
    A thread-safe state manager that mimics some behaviors of Erlang's gen_server.
    """
    
    _instance = None
    _lock = threading.Lock()
    
    def __init__(self):
        """Initialize the state manager with an empty dictionary."""
        self._data = {}
        self._running = True
    
    @classmethod
    def get_instance(cls):
        """
        Get or create a singleton instance of the StateManager.
        Similar to gen_server:start_link().
        """
        if cls._instance is None:
            with cls._lock:
                if cls._instance is None:
                    cls._instance = cls()
        return cls._instance
    
    def store(self, key, value):
        """
        Store a key-value pair in the state.
        Similar to gen_server:call() with a store command.
        """
        with self._lock:
            if not self._running:
                return False
            self._data[key] = value
            return True
    
    def retrieve(self, key):
        """
        Retrieve a value by key from the state.
        Similar to gen_server:call() with a retrieve command.
        """
        with self._lock:
            if not self._running:
                return None
            return self._data.get(key, None)
    
    def get_all(self):
        """
        Get all key-value pairs from the state.
        """
        with self._lock:
            if not self._running:
                return {}
            return self._data.copy()
    
    def stop(self):
        """
        Stop the state manager and clear the data.
        Similar to gen_server:call() with a stop command.
        """
        with self._lock:
            self._running = False
            self._data.clear()
            StateManager._instance = None
            return True


# Convenience functions to mimic Erlang gen_server API
def start_link():
    """
    Start the state manager.
    Returns the singleton instance.
    """
    return StateManager.get_instance()


def store(key, value):
    """
    Store a key-value pair.
    """
    manager = StateManager.get_instance()
    return manager.store(key, value)


def retrieve(key):
    """
    Retrieve a value by key.
    """
    manager = StateManager.get_instance()
    return manager.retrieve(key)


def stop():
    """
    Stop the state manager.
    """
    manager = StateManager.get_instance()
    return manager.stop()


# Example usage
if __name__ == "__main__":
    # Start the state manager
    mgr = start_link()
    
    # Store some values
    store("name", "Erlang")
    store("paradigm", "Functional")
    store("used_by", ["WhatsApp", "Ericsson", "Heroku"])
    
    # Retrieve values
    print(f"Language name: {retrieve('name')}")
    print(f"Programming paradigm: {retrieve('paradigm')}")
    print(f"Used by: {retrieve('used_by')}")
    
    # Get all values
    print(f"All data: {mgr.get_all()}")
    
    # Stop the manager
    stop()