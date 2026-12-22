from chatwithdocs.models.llms.azure import get_model


llm = get_model()

result = llm.invoke("Hello")


print(result.content)