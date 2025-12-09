from loguru import logger
import pathlib

from pipecat.adapters.schemas.function_schema import FunctionSchema
from pipecat.adapters.schemas.tools_schema import ToolsSchema
from pipecat.services.llm_service import FunctionCallParams


# Path to knowledge base files
AWS_SUMMIT_KB_FILE_PATH = pathlib.Path(__file__).parent / "aws_shanghai_summit_kb.md"


async def get_aws_china_summit_2025_knowledge(params: FunctionCallParams):
    """
    Retrieve the entire content of the AWS China Summit 2025 knowledge base.

    Reads the aws_shanghai_summit_kb.md file and returns its contents as a string,
    providing comprehensive information about AWS China Summit 2025, including
    event details, speakers, sessions, and technical focus areas.

    Args:
        params: Function call parameters (no specific parameters required)

    Returns:
        Response object with the knowledge base content
    """
    try:
        # Read the AWS Summit knowledge base file
        with open(AWS_SUMMIT_KB_FILE_PATH, "r") as kb_file:
            kb_content = kb_file.read()

        logger.info(
            f"Successfully retrieved AWS Summit knowledge base from {AWS_SUMMIT_KB_FILE_PATH}"
        )

        # Return success response with the knowledge base content
        await params.result_callback(
            {
                "status": "success",
                "content": kb_content,
                "message": "Successfully retrieved AWS China Summit 2025 knowledge base",
            }
        )

    except Exception as e:
        logger.error(f"Error retrieving AWS Summit knowledge base: {e}")
        await params.result_callback(
            {
                "status": "error",
                "error": str(e),
                "message": "Failed to retrieve AWS China Summit 2025 knowledge base",
            }
        )

# AWS China Summit 2025 Knowledge base retrieval function schema definition
summit_knowledge_base_function = FunctionSchema(
    name="get_aws_china_summit_2025_knowledge",
    description="Comprehensive information about AWS China Summit 2025",
    properties={},
    required=[],
)

# Create sample tools schema with knowledge base functions
sample_tools = ToolsSchema(
    standard_tools=[
        summit_knowledge_base_function,
    ]
)
