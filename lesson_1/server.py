from http.server import SimpleHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs

import json
import time

class MyHandler(SimpleHTTPRequestHandler):
    def do_GET(self):
        t1 = time.perf_counter()
        parsed_url = urlparse(self.path)

        if parsed_url.path == '/headers':
            query = parse_qs(parsed_url.query)
            delay_query = query.get('delay')
            print_text = 'Normal request took:'

            if delay_query:
                print_text = 'Delayed request took:'
                time.sleep(int(delay_query[0]))


            self.send_response(200)
            self.send_header('Content-Type', 'application/json')
            self.end_headers()
            self.wfile.write(json.dumps(dict(self.headers)).encode())

            t2 = time.perf_counter()
            exec_time = t2 - t1
            
            print('-------------')
            print(f"{print_text} {exec_time:.2f} seconds")
            print('-------------')
            
            return

        super().do_GET()

HTTPServer(('', 8000), MyHandler).serve_forever()