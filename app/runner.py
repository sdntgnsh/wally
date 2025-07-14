from app.tools.search_product_tool.tool import search_product , get_product_details_by_id
from app.tools.recommend_product_tool.tool import run_recommendation_pipeline
from app.tools.search_location_tool.tool import search_location
from app.tools.shopping_list_tool.tool import update_shopping_list




def call_function(tool_name: str, tool_input: dict):
    if tool_name == "search_product":
        return search_product(**tool_input)
    elif tool_name == "get_product_details_by_id":
        return get_product_details_by_id(**tool_input)
    elif tool_name == "run_recommendation_pipeline":
        return run_recommendation_pipeline(**tool_input)
    elif tool_name == "search_location":
        return search_location(**tool_input)
    elif tool_name == "update_shopping_list":
        return update_shopping_list(**tool_input)
    else:
        raise ValueError(f"Tool {tool_name} not found")








