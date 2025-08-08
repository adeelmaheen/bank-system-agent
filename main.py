import os
import rich
import random
import asyncio
from agents import Agent, Runner, function_tool, input_guardrail, RunContextWrapper, TResponseInputItem, GuardrailFunctionOutput
from agents import InputGuardrailTripwireTriggered, output_guardrail, OutputGuardrailTripwireTriggered
from typing import Any
from dotenv import load_dotenv
from pydantic import BaseModel, Field
from input_guardrail import Check_Slang_Class, check_slang
from output_guardrail import Check_Response_Class, response_check
from tools import generate_customer_token, ServiceType, ToolInfo, identify_banking_purpose
from handoffs_agent import compaliance_agent,fraud_detection_agent,account_service_agent,account_opening_agent, transfer_agent, loan_agent, insurance_agent, investment_agent, mortgage_agent, customer_service_agent, account_type_agent
from openai.types.responses import ResponseTextDeltaEvent
load_dotenv()

greeting_agent = Agent(
        name = "greeting-agent",
        instructions = """
        - welcome the user nicely
        - always use the function tool of generate_customer_token to generate a token for the customer
        - if the user is not sure about the service they need, ask them to provide more
        You are a helpful assistant that can help with greeting customers.
        You will be given a ticket and you will need to determine if it is a valid ticket and if it is, you will need to assign it to the correct team.
        If it is not a valid ticket, you will need to reject it and provide a reason.
        use the following tools to help you:
        - use tool to generate token for the customer related to the service type   
        - if confidence > 0.8, send user to the right specialist agent based on the ticket
        - use identify_banking_purpose tool to understand user need.
        - always be polite and friendly and helpful
        you are a trigger agent that will be used to trigger the other agents.
        send the user to the right agent based on the ticket.
        if confidence > 0.8, send user to the right specialist agent based on the ticket
        if confidence < 0.8, send user to the account service agent
        if confidence < 0.8, send user to the greeting agent
        Example:
        Arguments for the generate_customer_token function:
        - service_type: "general" (default) - for general inquiries
        - service_type: "account_service" - for account service inquiries
        - service_type: "transfer_service" - for transfer service inquiries
        - service_type: "loan_service" - for loan service inquiries     
        - service_type: "insurance_service" - for insurance service inquiries
        - service_type: "investment_service" - for investment service inquiries
        - service_type: "mortgage_service" - for mortgage service inquiries
        - service_type: "customer_service" - for customer service inquiries
        - service_type: "opening_account" - for account opening inquiries
        - service_type: "account_type" - for account type inquiries

        """,
        model = "gpt-4.1-mini",
        handoffs = [account_service_agent,account_opening_agent,compaliance_agent,fraud_detection_agent, transfer_agent, loan_agent, insurance_agent, investment_agent, mortgage_agent, customer_service_agent, account_type_agent],
        tools = [generate_customer_token, identify_banking_purpose],
        input_guardrails = [check_slang],
        output_guardrails = [response_check]
)

# Run the Agent with loop and try except block
async def main():
    while True:
        try:

            print("\nWelcome to the Bank System Agent! 🏦")
            print("How can I assist you today? 🤔")
            user_input = input("\n 🤖 Enter your query \n(or type 'exit' to quit): ")
            if user_input.lower() == 'exit'or user_input.lower() == 'quit':
                print("Exiting the program. Goodbye! 🙋‍♀️🙋‍♂️")
                break

            
            result = Runner.run_streamed(
                greeting_agent,
                user_input,
            )

            async for event in result.stream_events():
                if event.type == "raw_response_event" and isinstance(event.data, ResponseTextDeltaEvent):
                    print(event.data.delta, end="", flush=True)


       
            print("Result: ", result.final_output)
            
            print("Guardrail didn't trip - this is unexpected")
        
        except InputGuardrailTripwireTriggered as e:
            print("🧜‍♂️ Input 🐱‍🏍 Guardrail 🐱‍👤 ", e)
        except OutputGuardrailTripwireTriggered as e:
            print("🧜‍♂️ Output 🐱‍🏍 Guardrail 🐱‍👤 ", e)



if __name__ == "__main__":
    asyncio.run(main())
