"""
Args and Kwargs
"""

def sum_all(*args):
    """Sums all receiveid args"""
    print(f"I've got the following args: {args}")
    print(f"Type: {type(args)}")
    return sum(args)

def create_config(**kwargs):
    """Creates config with default values"""
    config = {
        'host': kwargs.get('host', 'localhost'),
        'port': kwargs.get('port', 5432),
        'user': kwargs.get('user', 'admin'),
        'database': kwargs.get('database', 'default_db')
    }
    return config

def complete_function(mandatory, *args, optional='default', **kwargs):
    """Combines all args types"""
    print("=== Test ===")
    print(f"Mandatory: {mandatory}"),
    print(f"Args: {args}"),
    print(f"Optional: {optional}"),
    print(f"Kwargs: {kwargs}")

if __name__ == "__main__":
    print("\n --- Test #1 *args ---")
    result = sum_all(1, 2, 3, 4, 5)
    print(f"Result: {result}")

    print("\n --- Test #2 **kwargs ---")
    config = create_config(host='snowflake.com', user = 'nayib', password = 'secret')
    print(config)

    print("\n --- Test #3 Combined ---")
    complete_function("VALUE1", "extra1", "extra2", optional="modified", key="A")