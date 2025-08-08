from pydantic import BaseModel, Field
from agents import Agent, function_tool
import random
from dotenv import load_dotenv


# =========================================================================================

class ServiceType(BaseModel):
    service : str = Field(..., description="The type of service for which the token is generated.")
    confidence : float = Field(..., description="Confidence level of the identified service type.")
    keywords_detected : list[str] = Field(..., description="List of keywords detected in the customer request that led to the identification of the service type.")
    reason : str = Field(..., description="Message to the customer with the identified service type and confidence level.")

class ToolInfo(BaseModel):
    """ Class to hold information about the tool """
    token_number : str = Field(..., description="The token number generated for the customer")
    wait_time : str = Field(..., description="Estimated wait time for the customer")
    service_type : str = Field(..., description="Type of service for which the token is generated")
    message : str = Field(..., description="Message to the customer with the token number and wait time")

# =========================================================================================


# Tools

@function_tool
def identify_banking_purpose(customer_request: str) -> str:
    """Identify the purpose of the banking query or request of the customer.
    
    Args:
        query (str): The user's query related to banking services.
    
    Returns:
        str: The identified purpose of the banking query.
    """
    request = customer_request.lower()

    if ("balance" in request) or ("statement" in request) or ("account" in request):
        return ServiceType(
            service="account_service",
            confidence=0.9,
            keywords_detected=["balance", "statement"],
            reason="customer want to check their account 'balance' and 'statement'."
        )
    
    elif ("transfer" in request) or ("money transfer" in request) or ("bill payment" in request) or ("pay bills" in request) or ("send money" in request):
        return ServiceType(
            service="transfer_service",
            confidence=0.9,
            keywords_detected=["transfer", "money transfer", "bill payment", "pay bills", "send money"],
            reason="customer want to 'transfer' money or 'pay bills' or 'send money'."
        )

    elif ("loan" in request) or ("apply for loan" in request) or ("loan application" in request) or ("borrow" in request):
        return ServiceType(
            service="loan_service",
            confidence=0.9,
            keywords_detected=["loan", "apply for loan", "loan application", "borrow"],
            reason="customer want to 'apply for loan' or 'loan application'."
        )
    
    elif ("investment" in request):
        return  ServiceType(
            service="investment_service",
            confidence=0.9,
            keywords_detected=["investment"],
            reason="customer want to 'invest' their money."
        )

    elif ("insurance" in request):
        return  ServiceType(
            service="insurance_service",
            confidence=0.9,
            keywords_detected=["insurance"],
            reason="customer want to 'buy insurance'."
            )

    elif ("opening" in request) or ("new account" in request) or ("open account" in request) or ("create" in request):
        return ServiceType(
            service="account_opening_service",
            confidence=0.9,
            keywords_detected=["opening", "new account", "open account", "create"],
            reason="customer want to 'open new account'."
        )

    elif ("mortgage" in request) or ("home loan" in request) or ("property loan" in request):
        return ServiceType(
            service="mortgage_service",
            confidence=0.9,
            keywords_detected=["mortgage", "home loan", "property loan"],
            reason="customer want to 'apply for mortgage' or 'home loan'."
        )
    elif ("customer service" in request) or ("help" in request) or ("support" in request):
        return ServiceType(
            service="customer_service",
            confidence=0.9,
            keywords_detected=["customer service", "help", "support"],
            reason="customer want to 'contact customer service' or 'get help' or 'support'."
        )
    elif ("account type" in request) or ("type of account" in request) or ("which account" in request):
        return ServiceType(
            service="account_type_service",
            confidence=0.9,
            keywords_detected=["account type", "type of account", "which account"], 
            reason="customer want to know 'account type' or 'type of account' or 'which account'."
        )
    elif ("fraud" in request) or ("suspicious activity" in request) or ("report fraud" in request):
        return ServiceType(
            service="fraud_detection_service",
            confidence=0.9,
            keywords_detected=["fraud", "suspicious activity", "report fraud"],
            reason="customer want to 'report fraud' or 'suspicious activity'."
        )
    elif ("compliance" in request) or ("regulation" in request) or ("policy" in request):
        return ServiceType(
            service="compliance_service",
            confidence=0.9,
            keywords_detected=["compliance", "regulation", "policy"],
            reason="customer want to 'contact compliance' or 'regulation' or 'policy'."
        )
    else:
        return ServiceType(
            service="general",
            confidence=0.5,
            keywords_detected=["general", "inquiry", "query", "help", "support", "information", "assistance", "question", "need", "service"],
            reason="customer query is not clear, defaulting to 'general' service type."
        )


@function_tool
def generate_customer_token(service_type: str = "general")-> ToolInfo:
    """Generate a token number for the customer queue based on the service type.
    Args:
        service_type (str): The type of service for which the token is generated.
            Options include:
            - account_service
            - transfer_service
            - loan_service
            - insurance_service
            - investment_service
            - mortgage_service
            - customer_service
            - compliance_service
            - account_opening_service
            - account_type_service
            - fraud_detection_service
            - general (default) - for general inquiries

    
    """

    if service_type == "account_service":
        prefix = "ACCT"
        wait_time = "3-5 mints" 
        # print(f"Your token number for {service_type} is {token_number}. Please wait {wait_time} for your turn.")
    elif service_type == "transfer_service":
        prefix = "TRNS"
        wait_time = "1-2 mints"
        # print(f"Your token number for {service_type} is {token_number}. Please wait {wait_time} for your turn.")
    elif service_type == "loan_service":
        prefix = "LOAN"
        wait_time = "1-2 mints"
        # print(f"Your token number for {service_type} is {token_number}. Please wait {wait_time} for your turn.")
    elif service_type == "insurance_service":
        prefix = "INS"
        wait_time = "2-3 mints"
        # print(f"Your token number for {service_type} is {token_number}. Please wait {wait_time} for your turn.")
    elif service_type == "investment_service":
        prefix = "INV"
        wait_time = "2-3 mints"
        # print(f"Your token number for {service_type} is {token_number}. Please wait {wait_time} for your turn.")
    elif service_type == "mortgage_service":
        prefix = "MORT"
        wait_time = "2-3 mints"
        # print(f"Your token number for {service_type} is {token_number}. Please wait {wait_time} for your turn.")
    elif service_type == "customer_service":
        prefix = "CUST"
        wait_time = "4-5 mints"
        # print(f"Your token number for {service_type} is {token_number}. Please wait {wait_time} for your turn.")
    elif service_type == "fraud_detection_service":
        prefix = "FRAUD"
        wait_time = "5-10 mints"
        # print(f"Your token number for {service_type} is {token_number}. Please wait {wait_time} for your turn.")
    elif service_type == "compliance_service":
        prefix = "COMP"
        wait_time = "5-10 mints"
    else:
        prefix = "GEN"
        wait_time = "1-2 mints"
        # return "Invalid service type. Please try again."

    token_number = f"{prefix}{random.randint(10000, 99999)}"

    # message = f"Your token number for {service_type} is {token_number}. Please wait for your turn. Estimated wait time is {wait_time}."

    return ToolInfo(
        token_number=token_number,
        wait_time=wait_time,
        service_type=service_type,
        message= f"Your token number for {service_type} is {token_number}. Please wait for your turn. Estimated wait time is {wait_time}."

    )

