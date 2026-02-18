def build_response(status_code, headers, body):
    status_messages = {
        200: 'OK',
        400: 'Bad Request',
        404: 'Not Found',
        500: 'Internal Server Error'
    }
    reason = status_messages.get(status_code, 'Unknown')
    status_line = f'HTTP/1.1 {status_code} {reason}\r\n'

    headers = headers.copy()
    headers['Content-Length'] = str(len(body))

    header_lines = ''.join(f'{k}: {v}\r\n' for k, v in headers.items())
    response = status_line + header_lines + '\r\n'
    return response.encode() + body