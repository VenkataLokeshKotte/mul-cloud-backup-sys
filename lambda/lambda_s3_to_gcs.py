def handler(event, context):
    print("Lambda triggered with event:", event)
    return {"status": "ok"}
