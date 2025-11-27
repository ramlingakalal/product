import pytest
from product import get_product_info

def test_get_product_info():
    result = get_product_info("PROD202", "Laptop", 10, 65000)

    expected = (
        " Product ID : PROD202,\n"
        " Product Name : Laptop,\n"
        " Quantity : 10,\n"
        " Price : 65000"
    )
    assert result == expected