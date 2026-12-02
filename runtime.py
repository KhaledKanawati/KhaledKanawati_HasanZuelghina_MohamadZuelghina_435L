"""Entry point for one service, locally or in Compose."""
import argparse
import os
from waitress import serve
from app import create_app


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--service', default=os.environ.get('SERVICE', 'users'))
    parser.add_argument('--port', type=int, default=int(os.environ.get('PORT', '8000')))
    args = parser.parse_args()
    serve(create_app(service=args.service), host='0.0.0.0', port=args.port, threads=4)


if __name__ == '__main__':
    main()
