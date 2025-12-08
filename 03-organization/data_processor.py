"""
Problem 3: Data Processor

Create a flexible system for processing data.
Build functions that can work together in a pipeline.
"""

def load_data(source):
    """
    Load data from a source.
    For this exercise, source can be a list or dict.
    """
    # Your implementation
    pass


def filter_data(data, criteria):
    """
    Filter data based on criteria.
    Criteria could be a function that returns True/False.
    """
    # Your implementation
    pass


def transform_data(data, transformation):
    """
    Transform data using a transformation function.
    """
    # Your implementation
    pass


def export_data(data, format_type):
    """
    Export data in a specified format.
    """
    # Your implementation
    pass


class DataPipeline:
    """
    A class that chains operations together.
    """
    
    def __init__(self, data):
        """Initialize with data."""
        # Your implementation
        pass
    
    def filter(self, criteria):
        """Apply a filter."""
        # Your implementation
        pass
    
    def transform(self, transformation):
        """Apply a transformation."""
        # Your implementation
        pass
    
    def get_results(self):
        """Return the processed data."""
        # Your implementation
        pass


# Example usage
if __name__ == "__main__":
    # Sample sales data
    sales_data = [
        {"product": "Widget", "amount": 120, "region": "North"},
        {"product": "Gadget", "amount": 85, "region": "South"},
        {"product": "Widget", "amount": 200, "region": "East"},
        {"product": "Doohickey", "amount": 50, "region": "North"},
    ]
    
    # Use the pipeline to:
    # 1. Filter for sales over 100
    # 2. Add commission field (10% of amount)
    # 3. Format as report
    
    pass