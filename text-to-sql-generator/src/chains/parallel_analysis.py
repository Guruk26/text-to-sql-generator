"""Execute the four independent analysis chains as one parallel workflow."""

# Executing Analysis in Parallel
from langchain_core.runnables import (
    RunnableParallel,
    RunnablePassthrough
)

# Import all four analysis chains
from src.chains.analysis_chains import (
    schema_chain,
    intent_chain,
    ambiguity_chain,
    compatibility_chain
)


# Create parallel analysis workflow
parallel_analysis_chain = RunnableParallel(

    schema_analysis=schema_chain,

    intent_analysis=intent_chain,

    ambiguity_analysis=ambiguity_chain,

    compatibility_analysis=compatibility_chain,

    # Preserve the original user input
    original_input=RunnablePassthrough()

)


print("Parallel Analysis Chain created successfully!")
