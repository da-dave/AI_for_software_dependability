def handle_get_response(request, write_func, response_etag, response_content):
    if request.headers.get('If-None-Match') == response_etag:
        return 304
    else:
        if 'Content-Length' not in request.headers:
            content_length = len(response_content)
            request.headers['Content-Length'] = str(content_length)
        write_func(response_content)
        return 200
