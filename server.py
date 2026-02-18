import socket
import time
from concurrent.futures import ThreadPoolExecutor
from logger import setup_logger, log_request
from router import Router
from controllers import home_controller, about_controller, time_controller, echo_controller
from http_parser import parse_http_request
from response import build_response

HOST = '127.0.0.1'
PORT = 8080
MAX_WORKERS = 10

router = Router()
router.add_route('GET', '/', home_controller)
router.add_route('GET', '/about', about_controller)
router.add_route('GET', '/api/time', time_controller)
router.add_route('POST', '/echo', echo_controller)

logger = setup_logger()

def handle_client(client_socket, client_address):
    start_time = time.time()
    request_data = b''
    try:
        while True:
            chunk = client_socket.recv(1024)
            if not chunk:
                break
            request_data += chunk
            if b'\r\n\r\n' in request_data:
                headers_end = request_data.find(b'\r\n\r\n') + 4
                headers_part = request_data[:headers_end]
                body_part = request_data[headers_end:]
                content_length = 0
                for line in headers_part.split(b'\r\n'):
                    if line.lower().startswith(b'content-length:'):
                        content_length = int(line.split(b':')[1].strip())
                        break
                while len(body_part) < content_length:
                    chunk = client_socket.recv(1024)
                    if not chunk:
                        break
                    body_part += chunk
                request_data = headers_part + body_part
                break

        method, path, headers, body = parse_http_request(request_data)

        # Игнорируем запросы к favicon.ico (частая причина сбоев)
        if path == '/favicon.ico':
            response_data = build_response(404, {}, b'')
            client_socket.sendall(response_data)
            duration = time.time() - start_time
            log_request(logger, method, path, 404, duration)
            return

        controller = router.match(method, path)
        if controller is None:
            status = 404
            response_body = b'<h1>404 Not Found</h1>'
            headers = {'Content-Type': 'text/html'}
        else:
            status, headers, response_body = controller(method, path, headers, body)

        response_data = build_response(status, headers, response_body)
        client_socket.sendall(response_data)

        duration = time.time() - start_time
        log_request(logger, method, path, status, duration)

    except ValueError as e:
        logger.error(f"Bad request from {client_address}: {e}")
        try:
            response_data = build_response(400, {'Content-Type': 'text/plain'}, b'Bad Request')
            client_socket.sendall(response_data)
        except:
            pass
    except Exception as e:
        logger.error(f"Error handling client {client_address}: {e}")
        try:
            response_data = build_response(500, {'Content-Type': 'text/plain'}, b'Internal Server Error')
            client_socket.sendall(response_data)
        except:
            pass
    finally:
        client_socket.close()

def start_server():
    server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
    server_socket.bind((HOST, PORT))
    server_socket.listen(5)
    logger.info(f"Server listening on {HOST}:{PORT}")

    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:
        try:
            while True:
                client_socket, client_address = server_socket.accept()
                logger.info(f"Accepted connection from {client_address}")
                executor.submit(handle_client, client_socket, client_address)
        except KeyboardInterrupt:
            logger.info("Server shutting down.")
        finally:
            server_socket.close()

if __name__ == '__main__':
    start_server()