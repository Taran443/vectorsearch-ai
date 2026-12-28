import numpy as np

# Created vectors for understanding embedding
# Represents weather, water and sport

rain = np.array([0.9,0.8,0.1])
umbrella = np.array([0.8,0.9,0.2])
football = np.array([0.1,0.2,0.9])

swimming = np.array([0.6, 0.9, 0.8])
sunshine = np.array([0.9, 0.6,0.4])
tennis = np.array([0.6,0.1,0.9])

#Display the vector




print("Rain:", rain)
print("Umbrella:", umbrella)
print("Football:", football)

print("Swimming:", swimming)
print("Sunshine:", sunshine)
print("Tennis:", tennis)


def cosine_similarity(vector_a, vector_b):
    dot_product = np.dot(vector_a, vector_b)
    magnitude_a = np.linalg.norm(vector_a)
    magnitude_b = np.linalg.norm(vector_b)

    similarity = dot_product / (magnitude_a * magnitude_b)
    return similarity


print("Rain and Umbrella:", cosine_similarity(rain, umbrella))
print("Rain and Football:", cosine_similarity(rain, football))

print("Football and Tennis:", cosine_similarity(football, tennis))
print("Rain and Sunshine:", cosine_similarity(rain ,sunshine))
print("Swimming and Football:", cosine_similarity(swimming, football))

