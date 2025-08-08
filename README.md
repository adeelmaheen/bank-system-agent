# Professional Banking System - Setup Guide

## Overview
This professional banking system demonstrates a complete multi-agent architecture using OpenAI's Agents SDK. The system incorporates all university assessment requirements including multi-agent coordination, handoff mechanisms, function tools, guardrails, context memory, streaming capabilities, and web search integration.

## Assessment Requirements Implementation

### 1. Multi-Agent System Architecture
The system implements six specialized agents that work together to provide comprehensive banking services:

**Customer Service Agent** serves as the primary interface, handling initial customer interactions and routing requests to appropriate specialists. This agent maintains the overall customer experience while coordinating with other agents as needed.

**Transaction Processing Agent** manages all financial operations including deposits, withdrawals, transfers, and payment processing. It implements sophisticated validation and guardrail systems to ensure secure transaction execution.

**Fraud Detection Agent** provides continuous monitoring for suspicious activities and implements risk assessment protocols. This agent analyzes transaction patterns and coordinates with other agents when security concerns arise.

**Loan Management Agent** handles the complete loan lifecycle from applications through approval processes and ongoing servicing. It evaluates creditworthiness and manages all loan-related documentation and communications.

**Compliance Agent** ensures all banking operations meet regulatory requirements. It monitors for compliance violations, generates required reports, and maintains comprehensive audit trails for regulatory purposes.

**Account Management Agent** specializes in account creation, modification, and closure processes while managing customer profile updates and account-related documentation.

### 2. Handoff System Implementation
The system implements a sophisticated handoff mechanism that preserves complete conversation context when transferring customers between agents. The handoff system maintains conversation history, customer data, and transaction context throughout the entire customer journey.

The routing system automatically determines the appropriate specialist agent based on customer request classification. Each handoff includes comprehensive context transfer ensuring seamless customer experience regardless of how many agents are involved in resolving their request.

### 3. Function Tools Integration
Each agent implements specific function tools tailored to their operational domain:

Transaction agents utilize tools for balance inquiries, transaction execution, and validation processes. Fraud detection agents employ risk analysis and suspicious activity flagging tools. Loan agents use creditworthiness evaluation and loan processing tools. Compliance agents implement regulatory validation and audit trail generation tools.

### 4. Guardrails System
The system implements multiple layers of protection through comprehensive guardrails. Transaction limits prevent unauthorized high-value operations. Account status validations ensure only active accounts can perform transactions. Fraud detection patterns flag potentially suspicious activities for review.

The guardrails system validates every transaction against multiple security criteria including balance verification, transaction limits, account status checks, and fraud pattern detection. The system automatically prevents operations that violate banking regulations or security protocols.

### 5. Context Memory System
The advanced context memory implementation maintains comprehensive conversation state across all agent interactions. The system stores conversation history, customer data, transaction records, and agent involvement throughout each session.

Context memory ensures seamless handoffs between agents by providing complete interaction history to receiving agents. This eliminates the need for customers to repeat information and maintains continuity throughout complex banking operations.

## Installation & Setup

### Prerequisites
- Python 3.8 or higher
- OpenAI API key with access to Assistants API
- Required Python packages (see requirements.txt)

### Installation Steps

1. **Clone and Setup Environment**
   ```bash
   git clone <repository-url>
   cd banking-system-agent
   python -m venv banking_env
   source banking_env/bin/activate  # On Windows: banking_env\Scripts\activate
   ```

2. **Install Dependencies**
   ```bash
   pip install openai asyncio python-dotenv
   ```

3. **Environment Configuration**
   Create a `.env` file in the project root:
   ```
   OPENAI_API_KEY=your_openai_api_key_here
   
   ```
   
   Or use the setup script:
   ```bash
   python setup_env.py
   ```

4. **Run the Banking System**
   ```bash
   python cli.py
   ```
   
   For simple mode (if you encounter API issues):
   ```bash
   USE_SIMPLE_MODE=true python cli.py
   ```

## System Architecture

### Agent Responsibilities

**CustomerServiceAgent**
- Primary customer interface and request routing
- General account inquiries and basic information
- Coordination between specialized agents
- Customer experience management

**TransactionProcessingAgent**
- Financial transaction execution (deposits, withdrawals, transfers)
- Transaction validation and security checks
- Balance management and account updates
- Transaction history and audit trails

**FraudDetectionAgent**
- Real-time transaction monitoring
- Suspicious activity pattern recognition
- Risk assessment and threat analysis
- Security alert coordination

**LoanManagementAgent**
- Loan application processing and evaluation
- Credit assessment and approval workflows
- Loan servicing and payment management
- Interest calculation and term management

**ComplianceAgent**
- Regulatory compliance monitoring
- Anti-money laundering (AML) protocols
- Audit trail maintenance and reporting
- Data protection and privacy compliance

### Data Flow Architecture

The system maintains data consistency through a centralized database simulation that all agents access. Context memory ensures conversation continuity while guardrails provide security validation at every operation level.

Transaction processing follows a structured workflow: request validation, guardrail checks, fraud analysis, compliance verification, and execution with comprehensive logging.

## Usage Examples

### Basic Banking Operations
```
🏦 Banking> check balance for account ACC12345
🔄 Processing with CustomerServiceAgent...
✅ Your account ACC12345 has a current balance of $2,547.89

🏦 Banking> transfer $500 from ACC12345 to ACC67890
🔄 Processing with TransactionProcessingAgent...
✅ Transfer of $500.00 completed successfully. Transaction ID: TXN-abc123
```

### Loan Applications
```
🏦 Banking> apply for personal loan of $15000
🔄 Processing with LoanManagementAgent...
✅ Loan application submitted. Application ID: LOAN-xyz789. 
   Our underwriting team will review your application within 24-48 hours.
```

### Security and Fraud Reporting
```
🏦 Banking> report suspicious transaction on my account
🔄 Processing with FraudDetectionAgent...
✅ Security report filed. Case ID: FRAUD-def456. 
   Your account has been flagged for enhanced monitoring.
```

## Advanced Features

### Context Memory Persistence
The system maintains conversation context across sessions, allowing agents to reference previous interactions and build comprehensive customer relationships over time.

### Multi-Agent Coordination
Agents automatically collaborate on complex requests that require multiple specializations. For example, a large international transfer might involve the Transaction Agent for processing, Fraud Agent for security validation, and Compliance Agent for regulatory verification.

### Real-Time Streaming
Long-running operations provide continuous status updates, ensuring customers remain informed throughout complex banking processes.

### Intelligent Request Routing
The system automatically analyzes customer requests and routes them to the most appropriate specialist agent, reducing response time and improving service quality.

## Troubleshooting

### Common Issues

**Organization Mismatch Error**
```
Error code: 401 - {'error': {'message': 'OpenAI-Organization header should match organization for API key'}}
```
**Solution:**
1. Unset the organization ID: `unset OPENAI_ORG_ID`
2. Or use simple mode: `USE_SIMPLE_MODE=true python cli.py`

**API Key Issues**
- Ensure your API key is valid and has access to GPT-4 models
- Check that your API key has sufficient credits
- Verify the API key format (should start with `sk-`)

**Assistant API Issues**
- If you encounter issues with the assistants API, use simple mode
- Simple mode uses chat completions instead of assistants
- Set environment variable: `USE_SIMPLE_MODE=true`

### Environment Setup

Use the setup script for easy configuration:
```bash
python setup_env.py
```

## Security Considerations

### Data Protection
All customer data is handled with strict privacy controls. The system implements role-based access controls ensuring agents only access information necessary for their specific functions.

### Transaction Security
Multiple validation layers protect against unauthorized transactions. The guardrails system prevents operations that exceed limits, violate policies, or trigger fraud detection algorithms.

### Audit Compliance
Every system operation is logged with comprehensive audit trails. The compliance agent ensures all activities meet regulatory requirements and maintains detailed records for regulatory reporting.

## Testing and Validation

### Unit Testing
Each agent includes comprehensive testing for all function tools and decision logic. The testing framework validates both successful operations and error handling scenarios.

### Integration Testing
The handoff system and multi-agent coordination undergo thorough testing to ensure seamless customer experience across all possible interaction patterns.

### Security Testing
The guardrails system is tested against various attack scenarios to ensure robust protection against fraudulent activities and unauthorized access attempts.

## Performance Optimization

### Asynchronous Processing
The system utilizes Python's asyncio framework for efficient concurrent processing of multiple customer requests without blocking operations.

### Memory Management
Context memory implements intelligent data retention policies to balance comprehensive conversation history with system performance requirements.

### Scalability Considerations
The modular agent architecture supports horizontal scaling by allowing multiple instances of specialized agents to handle increased transaction volumes.

## Regulatory Compliance

### Banking Regulations
The system implements standard banking regulatory requirements including transaction reporting, customer identification, and anti-money laundering protocols.

### Data Privacy
Customer data handling complies with financial privacy regulations including secure storage, access controls, and data retention policies.

### Audit Requirements
The compliance agent maintains comprehensive audit trails supporting regulatory examinations and internal risk management processes.

## Future Enhancements

### Machine Learning Integration
Future versions could incorporate machine learning models for enhanced fraud detection, credit scoring, and personalized customer service recommendations.

### Blockchain Integration
Integration with blockchain networks could provide enhanced security and transparency for high-value transactions and loan management processes.

### API Extensions
The system architecture supports extension with additional APIs for external integrations such as credit bureaus, regulatory reporting systems, and third-party financial services.

## Troubleshooting

### Common Issues
- **API Key Errors**: Ensure OPENAI_API_KEY is correctly set in environment variables
- **Agent Initialization Failures**: Verify OpenAI API access and sufficient credits
- **Context Memory Issues**: Check system memory availability for large conversation histories
- **Transaction Failures**: Review guardrails logs for validation errors

### Support Resources
- OpenAI API Documentation: https://platform.openai.com/docs
- System Logs: Check `banking_system.log` for detailed operation logs
- Error Tracking: All exceptions are logged with comprehensive context information

This professional banking system demonstrates enterprise-level multi-agent architecture while fulfilling all university assessment requirements through practical implementation of advanced AI coordination patterns.