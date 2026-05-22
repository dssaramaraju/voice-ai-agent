from fastapi import APIRouter

from agent.ai_agent import (
    process_user_message
)

from agent.tool_executor import (
    execute_agent_action
)

from memory.memory_manager import (

    load_memory,

    save_memory,

    clear_memory
)


router = APIRouter()


@router.post("/ai")
def ai_agent(user_message: str):

    # =========================
    # LOAD MEMORY
    # =========================

    memory = load_memory()

    # =========================
    # AI REASONING
    # =========================

    ai_result = process_user_message(
        user_message
    )

    print("\nMODEL RESPONSE:")
    print(ai_result)

    intent = ai_result.get(
        "intent"
    )

    # =========================
    # CONTEXTUAL MEMORY FLOW
    # =========================

    # =====================================
    # EXISTING BOOK APPOINTMENT FLOW
    # =====================================

    if (
        memory.get("intent")
        == "book_appointment"
    ):

        # Missing doctor previously
        if (
            "doctor" not in memory
            and ai_result.get("doctor")
        ):

            memory["doctor"] = (
                ai_result.get("doctor")
                .strip()
                .lower()
            )

            save_memory(memory)

            return {
                "status": "pending",
                "message":
                "What time would you prefer?"
            }

        # Missing time previously
        elif (
            "doctor" in memory
            and ai_result.get("time")
        ):

            ai_result["intent"] = (
                "book_appointment"
            )

            ai_result["doctor"] = (
                memory["doctor"]
            )

            execution_result = (
                execute_agent_action(
                    ai_result
                )
            )

            if (
                execution_result.get(
                    "status"
                ) == "success"
            ):

                clear_memory()

            return {

                "ai_reasoning":
                ai_result,

                "execution_result":
                execution_result
            }

    # =====================================
    # EXISTING CANCEL FLOW
    # =====================================

    elif (
        memory.get("intent")
        == "cancel_appointment"
    ):

        # Missing doctor previously
        if (
            "doctor" not in memory
            and ai_result.get("doctor")
        ):

            memory["doctor"] = (
                ai_result.get("doctor")
                .strip()
                .lower()
            )

            save_memory(memory)

            return {

                "status": "pending",

                "message":
                "Which appointment time would you like to cancel?"
            }

        # Missing time previously
        elif (
            "doctor" in memory
            and ai_result.get("time")
        ):

            ai_result["intent"] = (
                "cancel_appointment"
            )

            ai_result["doctor"] = (
                memory["doctor"]
            )

            execution_result = (
                execute_agent_action(
                    ai_result
                )
            )

            if (
                execution_result.get(
                    "status"
                ) == "success"
            ):

                clear_memory()

            return {

                "ai_reasoning":
                ai_result,

                "execution_result":
                execution_result
            }

    # =========================
    # NEW BOOK REQUEST
    # =========================

    if intent == "book_appointment":

        # Missing doctor
        if not ai_result.get("doctor"):

            save_memory({

                "intent":
                "book_appointment"
            })

            return {

                "status": "pending",

                "message":
                "Which doctor would you like to book?"
            }

        # Missing time
        if not ai_result.get("time"):

            save_memory({

                "intent":
                "book_appointment",

                "doctor":
                ai_result.get("doctor")
                .strip()
                .lower()
            })

            return {

                "status": "pending",

                "message":
                "What time would you prefer?"
            }

    # =========================
    # NEW CANCEL REQUEST
    # =========================

    elif intent == "cancel_appointment":

        # Missing doctor
        if not ai_result.get("doctor"):

            save_memory({

                "intent":
                "cancel_appointment"
            })

            return {

                "status": "pending",

                "message":
                "Which doctor appointment would you like to cancel?"
            }

        # Missing time
        if not ai_result.get("time"):

            save_memory({

                "intent":
                "cancel_appointment",

                "doctor":
                ai_result.get("doctor")
                .strip()
                .lower()
            })

            return {

                "status": "pending",

                "message":
                "Which appointment time would you like to cancel?"
            }

    # =========================
    # NORMAL EXECUTION
    # =========================

    execution_result = execute_agent_action(
        ai_result
    )

    # =========================
    # CLEAR MEMORY AFTER SUCCESS
    # =========================

    if (
        execution_result.get(
            "status"
        ) == "success"
    ):

        clear_memory()

    return {

        "ai_reasoning":
        ai_result,

        "execution_result":
        execution_result
    }