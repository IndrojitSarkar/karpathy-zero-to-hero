import torch

# --- PILLAR 1: TENSORS ---
# Tensors are just multi-dimensional arrays (like matrices).
# 'requires_grad=True' tells PyTorch to track every mathematical operation applied to them.
a = torch.tensor([2.0, 3.0], requires_grad=True)
b = torch.tensor([4.0, 5.0], requires_grad=True)

print("--- PILLAR 1: TENSORS ---")
print("Tensor A:", a)
print("Tensor B:", b)

# Let's perform a simple operation: a * b
c = a * b
print("\nTensor C (A * B):", c)

# Reduce it to a single scalar value by summing the elements
d = c.sum()
print("Scalar D (Sum of C):", d)

# --- PILLAR 2: AUTOGRAD ---
# This is the engine that powers deep learning.
# Calling .backward() on our final scalar computes the calculus derivatives automatically.
d.backward()

print("\n--- PILLAR 2: AUTOGRAD ---")
# The gradient tells us: "How much does a change in A or B affect the final output D?"
print("Gradient of A (dD/da):", a.grad)
print("Gradient of B (dD/db):", b.grad)