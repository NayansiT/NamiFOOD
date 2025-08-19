
import db_helper
import generic_helper
from fastapi.responses import JSONResponse
from db_helper import get_order_status
from fastapi import FastAPI, Request

from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles



app = FastAPI()

# Mount static directory with name 'static'
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")


@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("index.html", {
        "request": request
    })

@app.post("/")
async def handle_request(request: Request):
    payload = await request.json()

    intent = payload['queryResult']['intent']['displayName']
    parameters=payload['queryResult']['parameters']
    output_contexts= payload['queryResult']['outputContexts']

    session_id = generic_helper.extract_session_id(output_contexts[0]['name'])




    intent_handler_dict = {
        'order-add-item:ongoing-order': add_to_order,
        'track.order- context:ongoing-tracking': track_order,
        'order.complete': complete_order,
        'order.remove-context:ongoing_order':remove_from_order,

    }

    handler = intent_handler_dict.get(intent)
    if handler:
        return handler(parameters, session_id)
    else:
        return JSONResponse(content={
            "fulfillmentText": "Sorry, I didn’t understand that. Can you please rephrase?"
        })


inprogress_orders = {}


def add_to_order(parameters : dict, session_id :str):
    food_items = parameters["food-item1"]
    quantities= parameters["number"]
    print(f"Session ID: {session_id}")
    print(f"In-progress Orders: {inprogress_orders}")

    if len(food_items)!=len(quantities):
        fulfillment_text= "Sorry I did not understand. Can you please specify food items and quantities"
    else:
        new_food_dict= dict(zip(food_items, quantities))

        if session_id in inprogress_orders:
            current_food_dict= inprogress_orders[session_id]
            current_food_dict.update(new_food_dict)
            inprogress_orders[session_id]= current_food_dict
        else:
            inprogress_orders[session_id]=new_food_dict



        order_str= generic_helper.get_str_from_food_dict((inprogress_orders[session_id]))


        fulfillment_text = f"So for you have : {order_str}. Do you need anything else ?"


    return JSONResponse(content={
        "fulfillmentText":fulfillment_text
    })


# main.py
def complete_order(parameters :dict, session_id : str):
    if session_id not in inprogress_orders:
        fulfillment_text = "I am having trouble finding your order. Sorry ! can you place a new order please ?"
    else:
        order = inprogress_orders[session_id]
        order_id = save_to_db(order)

        if order_id==-1:
            fulfillment_text = "Sorry I could not Process your order due to backend error. Please place a new order ."
        else:
            order_total= db_helper.get_total_order_price(order_id)
            fulfillment_text= f"Awesome . We have placed your order . Here is your order id :{order_id}.Your Order total is {order_total} which you can pay at the time of delivery."

        del inprogress_orders[session_id]

    return JSONResponse(content={
        "fulfillmentText": fulfillment_text
    })


def save_to_db(order : dict):

    next_order_id=db_helper.get_next_order_id()

    for food_item, quantity in order.items():
        rcode = db_helper.insert_order_item(
            food_item,
            quantity,
            next_order_id
        )
        if rcode == -1:
            return -1

    db_helper.insert_order_tracking(next_order_id, "in progress")

    return next_order_id

def track_order(parameters: dict , session_id :str):
    order_id = int(parameters['order_id'])
    order_status = db_helper.get_order_status(order_id)

    if order_status:
            fulfillment_text = f"Your order with ID {order_id} is currently {order_status}."
    else:
            fulfillment_text = f"Sorry, we couldn't find any order with ID {order_id}. Please check and try again."

    return JSONResponse(content={
        "fulfillmentText" : fulfillment_text
    })



def remove_from_order(parameters : dict, session_id :str):
    if session_id not in inprogress_orders:
        return JSONResponse(content={
            "fulfillmentText": "I am having trouble finding your order. Sorry ! Can you place a new order please."
        })
    current_order = inprogress_orders[session_id]
    food_items = parameters["food-item"]

    removed_items = []
    no_such_items = []
    for item in food_items:
        if item not in current_order:
            no_such_items.append(item)
        else:
            removed_items.append(item)
            del current_order[item]

    if len(removed_items)>0:
        fulfillment_text = f"Removed {",".join(removed_items)} from your order!"

    if len(no_such_items)>0:
        fulfillment_text = f"Your current order does not have {",".join(no_such_items)}"

    if len(current_order.keys())==0:
        fulfillment_text += " Your order is empty!"
    else:
        order_str = generic_helper.get_str_from_food_dict(current_order)
        fulfillment_text += f"Here is what is left in your order: {order_str}"

    return JSONResponse(content={
        "fulfillmentText": fulfillment_text
    })





