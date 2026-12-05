import argparse

import Pyro5.api


def main():
    parser = argparse.ArgumentParser(description="Connect to the Pyro5 product server.")
    parser.add_argument(
        "uri",
        help="Object URI printed by server.py, for example PYRO:product@localhost:50000",
    )
    args = parser.parse_args()

    with Pyro5.api.Proxy(args.uri) as product_service:
        product = product_service.get_product()
        print("Product received from server:")
        print(f"Name: {product['name']}")
        print(f"Price: ${product['price']:.2f}")


if __name__ == "__main__":
    main()
