def relu(x):
    """A simple ReLU activation function."""
    return max(0, x)

# Let's test it
test_value_1 = -5
test_value_2 = 10

print(f"The ReLU of {test_value_1} is {relu(test_value_1)}")
print(f"The ReLU of {test_value_2} is {relu(test_value_2)}")