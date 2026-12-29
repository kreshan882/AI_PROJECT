from langchain_aws import ChatBedrock

# ChatBedrock Model setup
llm = ChatBedrock(
    model_id="amazon.nova-lite-v1:0",
    region_name="us-east-1",
    model_kwargs={"temperature": 0.7}
)

# Call the model
response = llm.invoke("What is the capital of France?")

print(response.content)