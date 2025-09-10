# buyers/templatetags/dict_filters.py
from django import template

register = template.Library()

@register.filter
def get_item_multi(dictionary, args):
    """args is 'id,location' string like '5_North'"""
    key = str(args)
    return dictionary.get(key)
