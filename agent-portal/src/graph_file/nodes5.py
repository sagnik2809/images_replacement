def assign_images_to_template(state: PropertyDataState):
    print("STARTING IMAGE ASSIGNMENT NODE.")
    print('\n\n\n\n\n I am in assign_images_to_template function \n\n\n\n\n')

    llm = GoogleGenerativeAI(model="gemini-2.5-flash", api_key="AIzaSyCu1xdDn1abKcjt4eCJYHXhIwL4xuyr3qg")

    

    # pagewise_images is probably required for downstream logic, so keep as is
    pagewise_images = extract_pagewise_images(state['template_data'])
    state['image_json'] = pagewise_images
    print('\n\n\n now current state is: ', state)

    # Required by template but should be an empty string initially
    required_json_structure = """
    {
      "page_images": [
        {
          "page": "<page_name_or_section>",
          "image_slots": [
            {
              "slot": "<slot_identifier>",
              "selected_image": {
                "url": "<image_url>",
                "description": "<image_description>"
              }
            }
          ]
        }
      ]
    }
    """
    # state['image_json'] = ""  # This will be overwritten with the result later

    # Use the provided prompt template
    prompt_text = FINAL_CATALOGUE_IMAGE_SELECTION_TEMPLATE

    print('\n\n\n I am prompt_text:', prompt_text)

    prompt = PromptTemplate(template=prompt_text)
    chain = prompt | llm | JsonOutputParser()
    response = chain.invoke(state)
    print("==============================================")
    print(response)
    print("==============================================")
    #state['image_json'] = response

   # print('\n\n\n I am Image JSON:', state['image_json'])

    print("COMPLETED IMAGE ASSIGNMENT NODE.")
    
    print('\n\n\n State after image assignment:', state)
    return {"response": [response]}


