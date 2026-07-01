from PIL import Image


def generate_response(
    prompt,
    image,
    coding_mode,
    gemini_client,
    hf_client,
):
    """
    Generates AI response.
    First tries Gemini.
    If Gemini hits rate limit, switches to Hugging Face automatically.
    """

    final_prompt = prompt

    if coding_mode:
        final_prompt = (
            "[System Directives: "
            "Act as a Principal Software Engineer. "
            "Provide clean, optimized, production-ready solutions.]\n\n"
            + prompt
        )

    try:
        contents = []

        if image:
            contents.append(image)

        contents.append(final_prompt)

        response = gemini_client.models.generate_content(
            model="gemini-2.5-flash",
            contents=contents,
        )

        return response.text

    except Exception as e:

        if "429" in str(e) or "RESOURCE_EXHAUSTED" in str(e):

            try:

                if image:
                    final_prompt = (
                        "[User attached an image]\n\n"
                        + final_prompt
                    )

                response = hf_client.chat_completion(
                    model="Qwen/Qwen2.5-7B-Instruct",
                    messages=[
                        {
                            "role": "user",
                            "content": final_prompt,
                        }
                    ],
                    max_tokens=1200,
                )

                return response.choices[0].message.content

            except Exception as hf_error:
                return f"Backup model failed.\n\n{hf_error}"

        return f"Gemini Error:\n\n{e}"