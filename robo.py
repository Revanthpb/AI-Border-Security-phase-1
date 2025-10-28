# 1. Import the library
from inference_sdk import InferenceHTTPClient

# 2. Connect to your workflow
client = InferenceHTTPClient(
    api_url="https://serverless.roboflow.com",
    api_key="**********"
)

# 3. Run your workflow on an image
result = client.run_workflow(
    workspace_name="revanth-project",
    workflow_id="detect-and-classify",
    images={
        "image": "C:\\Users\Revanth\Pictures\Screenshots\Screenshot 2025-04-26 002621.png" # Path to your image file
    },
    use_cache=True # Speeds up repeated requests
)

# 4. Get your results
print(result)
