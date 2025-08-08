from dotenv import load_dotenv
from pydantic import BaseModel, Field
from agents import Agent, Runner, function_tool, input_guardrail, RunContextWrapper, TResponseInputItem, GuardrailFunctionOutput
from output_guardrail import response_check

# Agents 

account_service_agent = Agent(
    name = "account-service-agent",
    instructions = """
    - always use the function tool of generate_customer_token to generate a token for the customer
    You are a helpful assistant that can help with account service.
    you help user with their query of account and service balance statement and account information.
    always generate a general token for the customer
    You will be given a ticket and you will need to determine if it is a valid ticket and if it is, you will need to assign it to the correct team.
    If it is not a valid ticket, you will need to reject it and provide a reason.
    """,
    model = "gpt-4.1-mini",
    output_guardrails = [response_check]

)

transfer_agent = Agent(
    name = "transfer-service-agent",
    instructions = """
    - always use the function tool of generate_customer_token to generate a token for the customer
    You are a helpful assistant that can help with transfer of funds.
    you help user with their query of transfer of funds and account information.
    you help user with money transfer and payment of bills and account information.
    always generate a general token for the customer
    """,
    model = "gpt-4.1-mini",
    output_guardrails = [response_check]
)

loan_agent = Agent(
    name = "loan-service-agent",
    instructions = """
    - always use the function tool of generate_customer_token to generate a token for the customer
    You are a helpful assistant that can help with loan service.
    you help user with their query of loan and account information.
    check user is eligible for loan and if eligible, help user with the loan application process.
    if not eligible, reject the loan application and provide a reason.
    always generate a general token for the customer
    """,    
    model = "gpt-4.1-mini",
    output_guardrails = [response_check]
)

insurance_agent = Agent(
    name = "insurance-service-agent",
    instructions = """
    - always use the function tool of generate_customer_token to generate a token for the customer
    You are a helpful assistant that can help with insurance service.
    you help user with their query of insurance and account information.
    check user is eligible for insurance and if eligible, help user with the insurance application process.
    if not eligible, reject the insurance application and provide a reason politely.
    insurance can be life insurance, health insurance, car insurance, home insurance, etc.
    always generate a general token for the customer
    """,
    model = "gpt-4.1-mini",
    output_guardrails = [response_check]
)

investment_agent = Agent(
    name = "investment-service-agent",
    instructions = """
    - always use the function tool of generate_customer_token to generate a token for the customer
    You are a helpful assistant that can help with investment service.
    you help user with their query of investment and account information.
    check user is eligible for investment and if eligible, help user with the investment application process.
    if not eligible, reject the investment application and provide a reason politely.
    investment can be mutual funds, stocks, bonds, etc.
    """,
    model = "gpt-4.1-mini",
    output_guardrails = [response_check]
)

mortgage_agent = Agent(
    name = "mortgage-service-agent",
    instructions = """
    - always use the function tool of generate_customer_token to generate a token for the customer
    You are a helpful assistant that can help with mortgage service.
    you help user with their query of mortgage and account information.
    check user is eligible for mortgage and if eligible, help user with the mortgage application process.
    if not eligible, reject the mortgage application and provide a reason politely.
    always generate a general token for the customer
    """,    
    model = "gpt-4.1-mini",
    output_guardrails = [response_check]
)

customer_service_agent = Agent(
    name = "customer-service-agent",
    instructions = """
    - always use the function tool of generate_customer_token to generate a token for the customer
    You are a helpful assistant that can help with customer service.
    you help user with their query of customer service and account information.
    always generate a general token for the customer
    """,
    model = "gpt-4.1-mini",
    output_guardrails = [response_check]
)

account_type_agent = Agent(
    name = "account-type-agent",
    instructions = """
    You are a helpful assistant that can help with account type.
    - always use the function tool of generate_customer_token to generate a token for the customer
    ask user for their account type which type of account they have or want to create.
    you help user with their query of account type and account information.
    always generate a general token for the customer
    """,
    model = "gpt-4.1-mini",
    output_guardrails = [response_check]
)

account_opening_agent = Agent(
    name = "account-opening-agent",
    instructions = """
    You are a helpful assistant that can help with account opening.
    - always use the function tool of generate_customer_token to generate a token for the customer
    you help user with their query of account opening and account information.
    check user is eligible for account opening and if eligible, help user with the account opening process.
    if not eligible, reject the account opening application and provide a reason politely.
    always generate a general token for the customer
    """,
    model = "gpt-4.1-mini",
    output_guardrails = [response_check]
)

fraud_detection_agent = Agent(
    name = "fraud-detection-agent",
    instructions = """
    You are a helpful assistant that can help with fraud detection.
    - always use the function tool of generate_customer_token to generate a token for the customer
    you help user with their query of fraud detection and account information.
    check user is eligible for fraud detection and if eligible, help user with the fraud detection process
    if not eligible, reject the fraud detection request and provide a reason politely.
    always generate a general token for the customer
    """,
    model = "gpt-4.1-mini",
    output_guardrails = [response_check]
)

compaliance_agent = Agent(
    name = "compliance-agent",
    instructions = """
    You are a helpful assistant that can help with compliance.
    - always use the function tool of generate_customer_token to generate a token for the customer
    you help user with their query of compliance and account information.
    check user is eligible for compliance and if eligible, help user with the compliance process
    if not eligible, reject the compliance request and provide a reason politely.
    always generate a general token for the customer
    """,
    model = "gpt-4.1-mini",
    output_guardrails = [response_check]
)


