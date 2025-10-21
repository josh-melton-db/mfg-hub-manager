"""Chat message container component for the Streamlit Store App."""

import logging
import time

import streamlit as st

from utils.config import load_config
from utils.model_serving import query_endpoint

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def load_model_config():
    """Load model configuration from config.yaml."""

    config = load_config()
    return config.get("model", {})


def clean_session_messages():
    """Clean and validate existing messages in session state."""
    if "messages" not in st.session_state:
        return
        
    original_count = len(st.session_state.messages)
    cleaned_messages = []
    
    for msg in st.session_state.messages:
        # Skip non-dict messages
        if not isinstance(msg, dict):
            logger.warning(f"Removing non-dict message: {msg}")
            continue
            
        # Skip messages without role
        if "role" not in msg:
            logger.warning(f"Removing message without role: {msg}")
            continue
            
        # Skip messages without content
        if "content" not in msg:
            logger.warning(f"Removing message without content: {msg}")
            continue
            
        # Skip messages with empty content
        if msg["content"] is None or str(msg["content"]).strip() == "":
            logger.warning(f"Removing message with empty content: {msg}")
            continue
            
        # Fix invalid roles
        if msg["role"] not in ["user", "assistant", "system"]:
            logger.warning(f"Fixing invalid role '{msg['role']}' to 'user'")
            msg["role"] = "user"
            
        # Ensure content is a clean string
        msg["content"] = str(msg["content"]).strip()
        
        cleaned_messages.append(msg)
    
    # Update session state with cleaned messages
    st.session_state.messages = cleaned_messages
    
    if original_count != len(cleaned_messages):
        logger.info(f"Cleaned session messages: {original_count} -> {len(cleaned_messages)}")


def initialize_chat_state():
    """Initialize chat state in session."""
    if "messages" not in st.session_state:
        st.session_state.messages = []
    else:
        # Clean existing messages to remove any malformed ones
        clean_session_messages()
        
    if "chat_status" not in st.session_state:
        st.session_state.chat_status = (
            "available"  # available, typing, processing, error
        )
    if "last_activity" not in st.session_state:
        st.session_state.last_activity = time.time()


def update_chat_status(status):
    """Update the chat status."""
    st.session_state.chat_status = status
    st.session_state.last_activity = time.time()


def get_status_indicator():
    """Get the status indicator based on current chat status."""
    status_indicators = {
        "available": {
            "icon": "🟢",
            "text": "AI Assistant is ready",
            "color": "#28a745",
        },
        "typing": {"icon": "💭", "text": "AI is thinking...", "color": "#007bff"},
        "processing": {
            "icon": "⚡",
            "text": "Processing your request...",
            "color": "#ffc107",
        },
        "error": {"icon": "🔴", "text": "Connection error", "color": "#dc3545"},
    }
    return status_indicators.get(
        st.session_state.chat_status, status_indicators["available"]
    )


def show_chat_status():
    """Display the current chat status with dark mode support."""
    status = get_status_indicator()

    st.markdown(
        f"""
    <div class="chat-status" style="
        display: flex;
        align-items: center;
        padding: 0.5rem;
        border-radius: 8px;
        margin-bottom: 1rem;
        font-size: 0.9rem;
    ">
        <span style="margin-right: 0.5rem; font-size: 1.1rem;">{status["icon"]}</span>
        <span style="color: {status["color"]}; font-weight: 500;">{status["text"]}</span>
    </div>
    """,
        unsafe_allow_html=True,
    )


def display_chat_message(message):
    """Display a single chat message."""
    with st.chat_message(message["role"]):
        st.write(message["content"])


def show_chat_messages():
    """Display all chat messages in the container."""
    for message in st.session_state.messages:
        display_chat_message(message)


def add_message_to_chat(role, content):
    """Add a message to the chat history."""
    # Validate role
    if role not in ["user", "assistant", "system"]:
        logger.warning(f"Invalid role '{role}', using 'user' instead")
        role = "user"
    
    # Validate content
    if content is None or str(content).strip() == "":
        logger.warning(f"Empty content for role '{role}', skipping message")
        return
    
    # Ensure content is a string
    content = str(content).strip()
    
    # Create validated message
    message = {"role": role, "content": content}
    
    st.session_state.messages.append(message)
    update_chat_status("available")
    
    # Log for debugging
    logger.debug(f"Added message to chat: {message}")


def show_typing_indicator():
    """Show a typing indicator while AI is processing."""
    with st.chat_message("assistant"):
        st.markdown(
            """
        <div style="
            display: flex;
            align-items: center;
            color: #666;
            font-style: italic;
        ">
            <div style="
                display: inline-block;
                width: 8px;
                height: 8px;
                border-radius: 50%;
                background: #007bff;
                margin-right: 4px;
                animation: typing 1.4s infinite ease-in-out;
            "></div>
            <div style="
                display: inline-block;
                width: 8px;
                height: 8px;
                border-radius: 50%;
                background: #007bff;
                margin-right: 4px;
                animation: typing 1.4s infinite ease-in-out 0.2s;
            "></div>
            <div style="
                display: inline-block;
                width: 8px;
                height: 8px;
                border-radius: 50%;
                background: #007bff;
                margin-right: 8px;
                animation: typing 1.4s infinite ease-in-out 0.4s;
            "></div>
            AI is typing...
        </div>
        
        <style>
        @keyframes typing {
            0%, 60%, 100% {
                transform: translateY(0);
                opacity: 0.5;
            }
            30% {
                transform: translateY(-10px);
                opacity: 1;
            }
        }
        </style>
        """,
            unsafe_allow_html=True,
        )


def debug_chat_state():
    """Debug function to inspect complete chat state and context."""
    print("\n" + "="*60)
    print("🐛 DEBUG: Complete Chat State Inspection")
    print("="*60)
    
    # Session state info
    print("🔍 SESSION STATE:")
    print(f"  🏪 Store ID: {st.session_state.get('store_id', 'Not set')}")
    print(f"  🏪 Store Name: {st.session_state.get('store_name', 'Not set')}")
    print(f"  👤 User Role: {st.session_state.get('user_role', 'Not set')}")
    print(f"  🧵 Thread ID: {st.session_state.get('thread_id', 'Not set')}")
    print(f"  💬 Chat Status: {st.session_state.get('chat_status', 'Not set')}")
    print(f"  ⏳ Waiting for Response: {st.session_state.get('waiting_for_response', 'Not set')}")
    
    # Store details
    if st.session_state.get('store_details'):
        print(f"\n🏪 STORE DETAILS:")
        store_details = st.session_state.store_details
        for key, value in store_details.items():
            print(f"  {key}: {value}")
    
    # Config info
    if st.session_state.get('config'):
        print(f"\n⚙️ MODEL CONFIG:")
        model_config = st.session_state.config.get('model', {})
        for key, value in model_config.items():
            print(f"  {key}: {value}")
    
    # Messages
    messages = st.session_state.get('messages', [])
    print(f"\n💬 MESSAGES ({len(messages)} total):")
    for i, msg in enumerate(messages):
        print(f"  Message {i}: {msg}")
        
    print("="*60 + "\n")
    
    # Also call the existing debug_messages function
    debug_messages()


def get_model_response(messages, model_config):
    """Get response from the AI model."""
    # 🐛 DEBUG: Show input messages before validation
    print("\n" + "="*50)
    print("🐛 DEBUG: Input Messages Before Validation")
    print("="*50)
    print(f"📝 Raw message count: {len(messages)}")
    for i, msg in enumerate(messages):
        print(f"  Raw Message {i}: {msg}")
    print("="*50 + "\n")
    
    # Validate and clean messages before sending to endpoint
    validated_messages = []
    for i, msg in enumerate(messages):
        print(f"🔍 Validating message {i}: {msg}")
        
        # Ensure message is a dictionary
        if not isinstance(msg, dict):
            print(f"  ❌ Skipping non-dict message: {msg}")
            logger.warning(f"Skipping non-dict message: {msg}")
            continue
            
        # Ensure message has required keys
        if "role" not in msg:
            print(f"  ❌ Skipping message without role: {msg}")
            logger.warning(f"Skipping message without role: {msg}")
            continue
            
        # Ensure message has either content or tool_calls
        if "content" not in msg and "tool_calls" not in msg:
            print(f"  ❌ Skipping message without content or tool_calls: {msg}")
            logger.warning(f"Skipping message without content or tool_calls: {msg}")
            continue
            
        # Ensure content is not empty if present
        if "content" in msg and (msg["content"] is None or str(msg["content"]).strip() == ""):
            print(f"  ❌ Skipping message with empty content: {msg}")
            logger.warning(f"Skipping message with empty content: {msg}")
            continue
            
        # Ensure role is valid
        if msg["role"] not in ["user", "assistant", "system"]:
            print(f"  ❌ Skipping message with invalid role: {msg}")
            logger.warning(f"Skipping message with invalid role: {msg}")
            continue
            
        # Only assistant messages can have tool_calls
        if "tool_calls" in msg and msg["role"] != "assistant":
            print(f"  ⚠️ Removing tool_calls from non-assistant message: {msg}")
            logger.warning(f"Removing tool_calls from non-assistant message: {msg}")
            cleaned_msg = {k: v for k, v in msg.items() if k != "tool_calls"}
            validated_messages.append(cleaned_msg)
            print(f"  ✅ Cleaned message added: {cleaned_msg}")
        else:
            validated_messages.append(msg)
            print(f"  ✅ Valid message added: {msg}")
    
    # Ensure we have at least one valid message
    if not validated_messages:
        error_msg = "No valid messages to send to endpoint"
        print(f"🚨 {error_msg}")
        logger.error(error_msg)
        raise ValueError(error_msg)
    
    # Prepare model parameters
    optional_params = {
        "temperature": model_config.get("temperature"),
        "max_tokens": model_config.get("max_tokens"),
        "stop": model_config.get("stop"),
        "n": model_config.get("n"),
        "stream": model_config.get("stream"),
    }
    # Remove None values
    optional_params = {k: v for k, v in optional_params.items() if v is not None}

    # Build custom_inputs with store context
    custom_inputs = {"configurable": {}}

    # Add store_num from session state store context
    if st.session_state.get("store_id"):
        # Use the numerical store_id directly as store_num
        custom_inputs["configurable"]["store_num"] = st.session_state.store_id

    # Add user_id if available (could be from user_role or a separate user identifier)
    if st.session_state.get("user_role"):
        # Use the employee name as user_id if available
        employee_name = (
            st.session_state.config.get("employees", {})
            .get(st.session_state.user_role, {})
            .get("name")
        )
        if employee_name:
            custom_inputs["configurable"]["user_id"] = employee_name
        else:
            custom_inputs["configurable"]["user_id"] = st.session_state.user_role

    # Add thread_id for conversation continuity
    if "thread_id" not in st.session_state:
        import uuid

        st.session_state.thread_id = str(uuid.uuid4())
    custom_inputs["configurable"]["thread_id"] = st.session_state.thread_id

    try:
        # Update status to processing
        update_chat_status("processing")

        # Get endpoint name from config if specified, otherwise use default resolution
        endpoint_name = model_config.get("agent_endpoint")
        
        # 🐛 DEBUG: Log all the parameters we're about to send
        print("\n" + "="*50)
        print("🐛 DEBUG: AI Assistant Chat Request")
        print("="*50)
        print(f"📡 Endpoint: {endpoint_name}")
        print(f"📝 Number of validated messages: {len(validated_messages)}")
        print(f"🏪 Store ID from session: {st.session_state.get('store_id')}")
        print(f"👤 User role from session: {st.session_state.get('user_role')}")
        print(f"🧵 Thread ID: {st.session_state.get('thread_id')}")
        
        print("\n📋 VALIDATED MESSAGES:")
        for i, msg in enumerate(validated_messages):
            print(f"  Message {i}: {msg}")
        
        print(f"\n🔧 CUSTOM INPUTS:")
        print(f"  {custom_inputs}")
        
        print(f"\n⚙️ OPTIONAL PARAMETERS:")
        print(f"  {optional_params}")
        print("="*50 + "\n")

        # Log the validated messages for debugging
        logger.info(f"🐛 Sending {len(validated_messages)} validated messages to endpoint")
        logger.debug(f"🐛 Validated messages: {validated_messages}")
        logger.debug(f"🐛 Custom inputs: {custom_inputs}")
        logger.debug(f"🐛 Optional params: {optional_params}")

        # TEMPORARILY MOCKED RESPONSE - Replace actual query_endpoint call
        # Comment out the real API call for testing:
        # response_messages, request_id = query_endpoint(
        #     messages=validated_messages,  # Use validated messages instead of raw messages
        #     endpoint_name=endpoint_name,
        #     custom_inputs=custom_inputs,
        #     **optional_params,
        # )
        
        # Simulate processing time with 2-second delay
        import time
        time.sleep(2)
        
        # Return the mocked response content
        mocked_response_content = """# Western Region Underperforming Stores Analysis

## Executive Summary

Based on the data analysis, two stores in the western region are currently underperforming compared to regional averages:

1. **Marina Market**
2. **Mission Market**

Both locations are generating sales below the western region average, with Mission Market showing more significant performance challenges.

## Performance Metrics

| Store Name | Total Sales | Total Complaints | Avg Satisfaction Score | Avg Performance Score |
|------------|-------------|------------------|------------------------|------------------------|
| Marina Market | $1,310,400 | 35 | 4.72 | 4.62 |
| Mission Market | $1,159,900 | 49 | 4.58 | 4.50 |

## Key Underperformance Factors

### Mission Market
- **Highest concern**: 49 customer complaints (40% more than Marina Market)
- Lower customer satisfaction scores (4.58/5.0)
- Lower employee performance ratings (4.50/5.0)
- Sales significantly below regional average

### Marina Market
- Better customer metrics than Mission Market but still underperforming on total sales
- Customer satisfaction (4.72/5.0) is relatively strong despite sales challenges

## Recommended Actions

1. **Mission Market**:
   - Conduct customer service retraining to address high complaint volume
   - Implement a performance improvement plan for staff
   - Review store layout and product assortment to improve conversion

2. **Marina Market**:
   - Analyze local market conditions and competition
   - Review pricing strategy and promotional effectiveness
   - Evaluate inventory mix against local demographics

3. **For Both Locations**:
   - Benchmark against top-performing western stores to identify operational gaps
   - Review staffing levels and scheduling optimization
   - Assess local marketing effectiveness and community engagement

Would you like me to provide a deeper analysis of any specific aspect of these underperforming stores, such as inventory management, staffing efficiency, or competitive positioning?"""

        # Mock the response structure to match what query_endpoint would return
        mocked_response_messages = [{"role": "assistant", "content": mocked_response_content}]
        mocked_request_id = "mocked_request_123"

        # 🐛 DEBUG: Log the mocked response
        print("\n" + "="*50)
        print("🐛 DEBUG: AI Assistant Mocked Response")
        print("="*50)
        print(f"📥 Request ID: {mocked_request_id}")
        print(f"📝 Number of response messages: {len(mocked_response_messages)}")
        print(f"📋 Response messages: {mocked_response_messages}")
        print("="*50 + "\n")

        # Get the last message from the mocked response
        if mocked_response_messages and len(mocked_response_messages) > 0:
            update_chat_status("available")
            return mocked_response_messages[-1].get("content", "")
        else:
            update_chat_status("error")
            return None
    except Exception as e:
        print(f"\n🚨 ERROR in get_model_response: {str(e)}")
        print(f"🚨 Exception type: {type(e).__name__}")
        logger.exception("Failed to get AI response")
        update_chat_status("error")
        raise e


def debug_messages():
    """Debug function to inspect current message state."""
    if "messages" not in st.session_state:
        logger.info("No messages in session state")
        return
        
    logger.info(f"Total messages in session: {len(st.session_state.messages)}")
    
    for i, msg in enumerate(st.session_state.messages):
        logger.info(f"Message {i}: {type(msg)} - {msg}")
        
        # Check for common issues
        if not isinstance(msg, dict):
            logger.warning(f"  ❌ Message {i} is not a dict")
        elif "role" not in msg:
            logger.warning(f"  ❌ Message {i} missing 'role' key")
        elif "content" not in msg:
            logger.warning(f"  ❌ Message {i} missing 'content' key")
        elif msg.get("content") is None or str(msg.get("content", "")).strip() == "":
            logger.warning(f"  ❌ Message {i} has empty content")
        elif msg.get("role") not in ["user", "assistant", "system"]:
            logger.warning(f"  ❌ Message {i} has invalid role: {msg.get('role')}")
        else:
            logger.info(f"  ✅ Message {i} is valid")


def clear_chat_history():
    """Clear all chat messages and reset conversation state."""
    st.session_state.messages = []
    if "thread_id" in st.session_state:
        # Generate new thread ID for fresh conversation
        import uuid
        st.session_state.thread_id = str(uuid.uuid4())
    st.session_state.waiting_for_response = False
    update_chat_status("available")
    logger.info("Chat history cleared")


def show_chat_container(config):
    """Display the chat message container with dark mode support."""
    # Initialize chat state
    initialize_chat_state()

    # Load model configuration
    model_config = st.session_state.config.get("model", {})

    # Get dark mode state for styling - consistent with app.py initialization
    dark_mode = st.session_state.get("dark_mode", False)
    
    # Dark mode friendly colors
    if dark_mode:
        bg_color = "#1f2937"
        text_color = "#f9fafb"
        border_color = "#374151"
        input_bg = "#374151"
        container_bg = "#111827"
        message_bg = "#374151"
    else:
        bg_color = "#ffffff"
        text_color = "#1f2937"
        border_color = "#e0e0e0"
        input_bg = "#f9fafb"
        container_bg = "#ffffff"
        message_bg = "#f8f9fa"

    # Chat message container with fixed layout and dark mode support
    st.markdown(
        f"""
    <style>
    /* Modal container dark mode styling */
    .streamlit-modal {{
        background-color: {container_bg} !important;
        color: {text_color} !important;
    }}
    .streamlit-modal .modal-content {{
        background-color: {container_bg} !important;
        color: {text_color} !important;
        border: 1px solid {border_color} !important;
    }}
    .streamlit-modal .modal-header {{
        background-color: {container_bg} !important;
        color: {text_color} !important;
        border-bottom: 1px solid {border_color} !important;
    }}
    .streamlit-modal .modal-body {{
        background-color: {container_bg} !important;
        color: {text_color} !important;
    }}
    .streamlit-modal .modal-footer {{
        background-color: {container_bg} !important;
        border-top: 1px solid {border_color} !important;
    }}
    /* Alternative selectors for different modal implementations */
    div[data-testid="modal"] {{
        background-color: {container_bg} !important;
        color: {text_color} !important;
    }}
    div[data-testid="modal"] > div {{
        background-color: {container_bg} !important;
        color: {text_color} !important;
    }}
    /* Target modal by class patterns */
    div[class*="modal"] {{
        background-color: {container_bg} !important;
        color: {text_color} !important;
    }}
    div[class*="Modal"] {{
        background-color: {container_bg} !important;
        color: {text_color} !important;
    }}
    
    .chat-container {{
        display: flex;
        flex-direction: column;
        height: 500px;
        max-height: 500px;
        background-color: {container_bg} !important;
        color: {text_color} !important;
    }}
    .chat-messages {{
        flex: 1;
        overflow-y: auto;
        padding: 1rem 0;
        margin-bottom: 1rem;
        border-bottom: 2px solid {border_color};
        max-height: 400px;
        background-color: {container_bg} !important;
    }}
    .chat-input-area {{
        position: sticky;
        bottom: 0;
        background: {bg_color} !important;
        padding: 1rem 0 0 0;
        border-top: 1px solid {border_color};
        z-index: 100;
    }}
    /* Ensure chat input stays visible and respects dark mode */
    .stChatInput {{
        position: sticky !important;
        bottom: 0 !important;
        background: {bg_color} !important;
        z-index: 101 !important;
    }}
    .stChatInput > div > div > div > div > div > textarea {{
        background-color: {input_bg} !important;
        color: {text_color} !important;
        border-color: {border_color} !important;
    }}
    /* Style chat messages for dark mode */
    .stChatMessage {{
        background-color: {message_bg} !important;
        color: {text_color} !important;
        border: 1px solid {border_color} !important;
    }}
    .stChatMessage [data-testid="chatAvatarIcon-user"],
    .stChatMessage [data-testid="chatAvatarIcon-assistant"] {{
        background-color: {input_bg} !important;
    }}
    /* Style status indicators for dark mode */
    .chat-status {{
        background: {message_bg} !important;
        color: {text_color} !important;
        border: 1px solid {border_color} !important;
    }}
    /* Additional styling for all text elements in modal */
    .streamlit-modal h1, .streamlit-modal h2, .streamlit-modal h3, 
    .streamlit-modal h4, .streamlit-modal h5, .streamlit-modal h6,
    .streamlit-modal p, .streamlit-modal div, .streamlit-modal span {{
        color: {text_color} !important;
    }}
    /* Style info messages in dark mode */
    .stInfo {{
        background-color: {message_bg} !important;
        color: {text_color} !important;
        border: 1px solid {border_color} !important;
    }}
    .stInfo > div {{
        color: {text_color} !important;
    }}
    </style>
    """,
        unsafe_allow_html=True,
    )

    with st.container():
        st.markdown("### 💬 AI Assistant")
        
        # Show chat status
        show_chat_status()

        # Chat messages container with scrolling
        with st.container():
            show_chat_messages()

        # Add a "Clear Chat" button
        if st.button("🗑️ Clear Chat History"):
            clear_chat_history()
            st.rerun()

        # Handle pending AI response if there's an unprocessed user message
        if (
            len(st.session_state.messages) > 0
            and st.session_state.messages[-1]["role"] == "user"
            and st.session_state.get("waiting_for_response", False)
        ):
            # Show typing indicator
            with st.chat_message("assistant"):
                with st.spinner("AI is thinking..."):
                    try:
                        # Get AI response
                        response = get_model_response(
                            st.session_state.messages, model_config
                        )

                        if response:
                            # Show response
                            st.write(response)
                            # Add to history
                            add_message_to_chat("assistant", response)
                            # Clear waiting flag
                            st.session_state.waiting_for_response = False
                            # Rerun to refresh display
                            st.rerun()
                        else:
                            update_chat_status("error")
                            st.error("Received empty response from the model.")
                            st.session_state.waiting_for_response = False
                    except Exception as e:
                        update_chat_status("error")
                        error_msg = str(e)
                        
                        # Handle specific error types with helpful messages
                        if "Restarting model process" in error_msg or "request timeout or OOM" in error_msg:
                            st.error(
                                "🚨 **Model Endpoint Issue**\n\n"
                                "The AI model is experiencing high load or memory issues. This usually happens with complex queries.\n\n"
                                "**Suggestions:**\n"
                                "- Try a simpler, more specific question\n"
                                "- Break your question into smaller parts\n"
                                "- Wait a few minutes and try again\n"
                                "- Contact your administrator if the issue persists"
                            )
                        elif "BAD_REQUEST" in error_msg and "Chat 'messages' input must be" in error_msg:
                            st.error(
                                "There was an issue with the message format. "
                                "Try clearing the chat and starting a new conversation."
                            )
                        elif "timeout" in error_msg.lower():
                            st.error(
                                "⏰ **Request Timeout**\n\n"
                                "Your request took too long to process. Try asking a more specific question."
                            )
                        else:
                            st.error(
                                "Sorry, I couldn't process your request. Please try again."
                            )
                        st.session_state.waiting_for_response = False

        # Fixed input area at bottom
        st.markdown('<div class="chat-input-area">', unsafe_allow_html=True)
        st.markdown("#### Ask a Question")
        placeholder_text = config.get("placeholder", "How can I help you today?")

        # Handle new user input
        user_input = st.chat_input(placeholder=placeholder_text)

        if user_input:
            # Update status to typing
            update_chat_status("typing")

            # Add user message to history immediately
            add_message_to_chat("user", user_input)

            # Set flag to indicate we're waiting for AI response
            st.session_state.waiting_for_response = True

            # Rerun to show the user message and trigger AI response
            st.rerun()

        st.markdown("</div>", unsafe_allow_html=True)


# Backward compatibility - alias for the old function name
def show_chat_widget(config):
    """Display the AI chat widget (deprecated - use show_chat_container instead)."""
    return show_chat_container(config)
