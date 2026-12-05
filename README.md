# Python RMI Lab (Pyro5)

This project translates the basic Java RMI client/server structure into Python
using Pyro5. `ProductService` is the remote object, and the server prints the
object URI that the client uses to connect.

## Files

- `product.py` - product data and the remotely callable product service
- `server.py` - creates and hosts the Pyro5 remote object
- `client.py` - connects to the server and displays the product

## Requirements

- Python 3.8 or newer
- Pyro5

Install Pyro5:

```powershell
py -m pip install Pyro5
```

## Run

Open two terminals in this project folder.

1. Start the server in the first terminal:

   ```powershell
   py server.py
   ```

2. Copy the complete `Object URI` printed by the server, then run the client
   in the second terminal. Substitute that URI for `<object-uri>`:

   ```powershell
   py client.py "<object-uri>"
   ```

   For example, on the same computer:

   ```powershell
   py client.py "PYRO:product@localhost:50000"
   ```

The client should print the sample product name and price. Keep the server
running while connecting. Use the actual URI printed by your server; its port
may differ from the example.

## Remote operations

The client can call `get_product()` to retrieve the current product. The remote
service also provides `update_product(name, price)` for setting a non-empty
name and non-negative numeric price. The sample client only demonstrates
retrieving the product.

## Screenshots

For the lab screenshots, show the server terminal with its printed URI and the
client terminal with the received product details.
