def parse_http_request(raw_data):
    try:
        parts = raw_data.split(b'\r\n\r\n', 1)
        header_part = parts[0]
        body = parts[1] if len(parts) > 1 else b''

        lines = header_part.split(b'\r\n')
        if not lines:
            raise ValueError("Empty request")
        request_line = lines[0].decode('utf-8', errors='ignore').strip()
        parts_line = request_line.split(' ')
        if len(parts_line) != 3:
            raise ValueError("Invalid request line")
        method, path, version = parts_line

        headers = {}
        for line in lines[1:]:
            if line:
                key, value = line.split(b':', 1)
                headers[key.decode().strip()] = value.decode().strip()

        return method, path, headers, body
    except Exception as e:
        raise ValueError(f"Failed to parse request: {e}")