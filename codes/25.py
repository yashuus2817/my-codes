# NumPy mathematical and statistical functions
import numpy as np

print("Enter elements for absolute:")
arr = list(map(int, input().split()))
print("Original array:", arr)
print("Absolute array:", np.absolute(arr))

print("Enter values for square root:")
arr1 = list(map(int, input().split()))
print("Original data:", arr1)
print("Square root values:", np.sqrt(arr1))

print("Enter values for square:")
arr2 = list(map(int, input().split()))
print("Original data:", arr2)
print("Square values:", np.square(arr2))

print("Enter values for operations:")
arr3 = list(map(int, input().split()))
print("Original array:", arr3)
print("Total sum:", np.sum(arr3))
print("Mean:", np.mean(arr3))
print("Standard deviation:", np.std(arr3))
print("Variance:", np.var(arr3))
print("Median:", np.median(arr3))
print("Cumulative sum:", np.cumsum(arr3))
print("Cumulative product:", np.cumprod(arr3))

print("Enter positive values for log operations:")
arr4 = list(map(float, input().split()))
print("Natural log:", np.log(arr4))
print("Base-2 log:", np.log2(arr4))
print("Base-10 log:", np.log10(arr4))

print("Enter elements for ceil and floor:")
arr5 = list(map(float, input().split()))
print("Ceil:", np.ceil(arr5))
print("Floor:", np.floor(arr5))
print("Sign of array:", np.sign(arr5))

degrees = np.array([0, 30, 45, 60, 90])
radians = np.deg2rad(degrees)
print("Sine values:", np.sin(radians))
print("Cosine values:", np.cos(radians))
print("Tangent values:", np.tan(radians))

sinh_vals = np.sinh(radians)
print("Sinh values:", sinh_vals)
print("Cosh values:", np.cosh(radians))
print("Tanh values:", np.tanh(radians))
print("Inverse hyperbolic sine:", np.arcsinh(sinh_vals))

print("Enter elements for maximum and minimum:")
arr6 = list(map(int, input().split()))
print("Index of maximum element:", np.argmax(arr6))
print("Index of minimum element:", np.argmin(arr6))
print("Maximum:", np.max(arr6))
print("Minimum:", np.min(arr6))
