from pydantic import BaseModel, Field


class Source(BaseModel):
    url: str = Field(description="The exact URL from a search result.")
    description: str = Field(description="A brief description of the source.")


class AgentResponse(BaseModel):
    answer: str = Field(description="The answer to the user's question.")
    sources: list[Source] = Field(
        default_factory=list,
        description="Sources cited in the answer, in order. Use an empty list for small talk.",
    )
