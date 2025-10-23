from typing import Any, List, Dict

def merge_dictionaries(*dicts: Dict[Any, Any]) -> Dict[Any, Any]:
    """
    Merge multiple dictionaries into a single dictionary.
    
    :param dicts: Variable length argument list of dictionaries to merge.
    :return: A single dictionary containing all the keys and values from the input dictionaries.
    """
    merged_dict = {}
    for dictionary in dicts:
        merged_dict.update(dictionary)
    return merged_dict

def find_common_elements(list1: List[Any], list2: List[Any]) -> List[Any]:
    """
    Find common elements between two lists.
    
    :param list1: First list of elements.
    :param list2: Second list of elements.
    :return: A list of elements that are common to both input lists.
    """
    return list(set(list1) & set(list2))

def validate_data(data: Any) -> bool:
    """
    Validate the data based on some conditions (placeholder function).
    
    :param data: Data to validate.
    :return: True if data is valid, False otherwise.
    """
    try:
        # Placeholder for actual validation logic
        if not isinstance(data, (int, float, str)):
            raise ValueError("Data type not supported.")
        return True
    except Exception as e:
        print(f"Error validating data: {e}")
        return False