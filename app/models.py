from pydantic import BaseModel


# Define a data structure for a flower.
class FlowerData(BaseModel):
    sepal_length: float
    sepal_width: float
    petal_length: float
    petal_width: float
