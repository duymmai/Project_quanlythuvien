from django import template

register = template.Library()

@register.filter
def get_item(dictionary, key):
    """Template filter để lấy item từ dict"""
    if dictionary is None:
        return None
    if not isinstance(dictionary, dict):
        return None
    return dictionary.get(key)

@register.simple_tag
def get_booking(availability_grid, room_id, time_str):
    """Template tag để lấy booking từ nested dict"""
    if not availability_grid:
        return None
    room_data = availability_grid.get(room_id)
    if not room_data:
        return None
    return room_data.get(time_str)

