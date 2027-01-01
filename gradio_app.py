"""Gradio web interface for entering a schema and generating SQL."""

import gradio as gr

from src.chains.main_chain import run_text_to_sql

from src.observability.langfuse_client import langfuse_client


# Main function called by Gradio
def generate_sql(database_schema, user_question, progress=gr.Progress()):

    try:

        progress(0, desc="Checking your request and generating SQL...")
        result = run_text_to_sql(
            database_schema,
            user_question
        )

        # Return structured results
        return (
            result.sql_query,
            result.explanation,
            ", ".join(result.tables_used),
            ", ".join(result.conditions_applied)
        )

    except Exception as error:

        return (
            "",
            f"Application error: {str(error)}",
            "",
            ""
        )


# Build Gradio interface
with gr.Blocks(
    title="AI-Powered Text-to-SQL Generator"
) as demo:

    gr.Markdown(
        """
        # AI-Powered Text-to-SQL Generator

        Convert natural-language questions into SQL queries
        using Generative AI.

        Enter your database schema and ask your question below.
        """
    )

    with gr.Row():

        with gr.Column():

            database_schema = gr.Textbox(
                label="Database Schema",
                placeholder=(
                    "Example:\n"
                    "users(id, name, age, city)"
                ),
                lines=6
            )

            user_question = gr.Textbox(
                label="Your Question",
                placeholder="Show all users older than 25.",
                lines=3
            )

            generate_button = gr.Button(
                "Generate SQL",
                variant="primary"
            )

        with gr.Column():

            sql_output = gr.Code(
                label="Generated SQL",
                language="sql",
                lines=8
            )

            explanation_output = gr.Textbox(
                label="SQL Explanation",
                lines=4
            )

            tables_output = gr.Textbox(
                label="Tables Used"
            )

            conditions_output = gr.Textbox(
                label="Conditions Applied"
            )

    generate_button.click(
        fn=generate_sql,
        inputs=[
            database_schema,
            user_question
        ],
        outputs=[
            sql_output,
            explanation_output,
            tables_output,
            conditions_output
        ]
    )


# Launch application
if __name__ == "__main__":

    try:
        demo.launch(
            theme=gr.themes.Soft(),
            server_name="127.0.0.1"
        )

    finally:
        if langfuse_client is not None:
            langfuse_client.flush()
