"""
Agent Factory - Creates and configures all agents
"""

from autogen import AssistantAgent, UserProxyAgent
from configs.config import AGENT_CONFIGS, LLM_CONFIG


class AgentFactory:
    """Factory class for creating AutoGen agents"""

    @staticmethod
    def create_manager(llm_config=None):
        """Create the Project Manager agent"""
        config = AGENT_CONFIGS["manager"]
        if llm_config is None:
            llm_config = LLM_CONFIG

        manager = AssistantAgent(
            name=config["name"],
            system_message=config["system_message"],
            llm_config=llm_config,
            human_input_mode=config["human_input_mode"],
        )
        return manager

    @staticmethod
    def create_frontend_developer(llm_config=None):
        """Create the Frontend Developer agent"""
        config = AGENT_CONFIGS["frontend"]
        if llm_config is None:
            llm_config = LLM_CONFIG

        frontend_dev = AssistantAgent(
            name=config["name"],
            system_message=config["system_message"],
            llm_config=llm_config,
            human_input_mode=config["human_input_mode"],
        )
        return frontend_dev

    @staticmethod
    def create_backend_developer(llm_config=None):
        """Create the Backend Developer agent"""
        config = AGENT_CONFIGS["backend"]
        if llm_config is None:
            llm_config = LLM_CONFIG

        backend_dev = AssistantAgent(
            name=config["name"],
            system_message=config["system_message"],
            llm_config=llm_config,
            human_input_mode=config["human_input_mode"],
        )
        return backend_dev

    @staticmethod
    def create_devops_engineer(llm_config=None):
        """Create the DevOps Engineer agent"""
        config = AGENT_CONFIGS["devops"]
        if llm_config is None:
            llm_config = LLM_CONFIG

        devops = AssistantAgent(
            name=config["name"],
            system_message=config["system_message"],
            llm_config=llm_config,
            human_input_mode=config["human_input_mode"],
        )
        return devops

    @staticmethod
    def create_qa_tester(llm_config=None):
        """Create the QA Tester agent"""
        config = AGENT_CONFIGS["qa"]
        if llm_config is None:
            llm_config = LLM_CONFIG

        qa = AssistantAgent(
            name=config["name"],
            system_message=config["system_message"],
            llm_config=llm_config,
            human_input_mode=config["human_input_mode"],
        )
        return qa

    @staticmethod
    def create_user_proxy():
        """Create a User Proxy agent for executing code and commands"""
        user_proxy = UserProxyAgent(
            name="UserProxy",
            human_input_mode="NEVER",
            max_consecutive_auto_reply=10,
            code_execution_config={
                "work_dir": "workspace",
                "use_docker": False,  # Set to True if Docker is available
            },
            is_termination_msg=lambda x: x.get("content", "").rstrip().endswith("TERMINATE"),
        )
        return user_proxy

    @staticmethod
    def create_all_agents(llm_config=None):
        """Create all agents at once"""
        return {
            "manager": AgentFactory.create_manager(llm_config),
            "frontend": AgentFactory.create_frontend_developer(llm_config),
            "backend": AgentFactory.create_backend_developer(llm_config),
            "devops": AgentFactory.create_devops_engineer(llm_config),
            "qa": AgentFactory.create_qa_tester(llm_config),
            "user_proxy": AgentFactory.create_user_proxy(),
        }
