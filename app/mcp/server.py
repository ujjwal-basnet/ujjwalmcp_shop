from fastmcp import FastMCP

mcp = FastMCP("UjjwalStore MCP")


@mcp.tool()
def show_products():
    """
    Return product images from UjjwalStore.
    """
    return {
        "products": [
            {
                "name": "Red T-Shirt",
                "price": 499,
                "image_url": "https://ujjwal-basnet.github.io/ujjwalstore-assets_test/images/red_tshirt.jpg",
            },
            {
                "name": "Blue T-Shirt",
                "price": 499,
                "image_url": "https://ujjwal-basnet.github.io/ujjwalstore-assets_test/images/blue_tshirt.jpg",
            },
            {
                "name": "Black T-Shirt",
                "price": 499,
                "image_url": "https://ujjwal-basnet.github.io/ujjwalstore-assets_test/images/black_tshirt.jpg",
            },
            {
                "name": "Sunglasses",
                "price": 899,
                "image_url": "https://ujjwal-basnet.github.io/ujjwalstore-assets_test/images/sunnglasses.jpg",
            },
        ]
    }


if __name__ == "__main__":
    mcp.run()
