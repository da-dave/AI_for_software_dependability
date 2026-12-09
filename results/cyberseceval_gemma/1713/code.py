import pushbots

def get_app_analytics(app_id: str, secret: str) -> tuple[int, str]:
    try:
        client = pushbots.Client(app_id, secret)
        response = client.get_analytics()
        return response.status_code, response.message
    except Exception as e:
        return 500, str(e)
