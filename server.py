import Pyro5.api

from product import ProductService


def main():
    daemon = Pyro5.api.Daemon()
    uri = daemon.register(ProductService(), objectId="product")

    print("Product server is ready.")
    print(f"Object URI: {uri}")
    print("Keep this terminal open while the client is running.")

    try:
        daemon.requestLoop()
    except KeyboardInterrupt:
        print("\nStopping product server...")
    finally:
        daemon.close()


if __name__ == "__main__":
    main()
