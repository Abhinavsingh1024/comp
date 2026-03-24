from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

# Load the model globally ONCE when the server starts
model = SentenceTransformer('all-MiniLM-L6-v2')

def read_file(filepath):
    with open(filepath, 'r') as f:
        return f.read()

def compute_semantic_similarity(file1_path, file2_path):
    # Use the globally loaded model
    code1 = read_file(file1_path)
    code2 = read_file(file2_path)
    embeddings = model.encode([code1, code2])
    similarity = cosine_similarity([embeddings[0]], [embeddings[1]])[0][0]
    return round(similarity * 100, 2)