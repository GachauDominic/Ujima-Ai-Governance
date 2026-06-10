import os

from crewai import LLM
from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai_tools import SerperDevTool






@CrewBase
class UjimaAiGovernanceEthicalSaccoLendingSystemCrew:
    """UjimaAiGovernanceEthicalSaccoLendingSystem crew"""

    
    @agent
    def scout_agent___financial_literacy_coach(self) -> Agent:
        
        
        return Agent(
            config=self.agents_config["scout_agent___financial_literacy_coach"],
            
            
            tools=[],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                
                
            ),
            
        )
        
    
    @agent
    def guardian_agent___loan_assessment_specialist(self) -> Agent:
        
        
        return Agent(
            config=self.agents_config["guardian_agent___loan_assessment_specialist"],
            
            
            tools=[],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                
                
            ),
            
        )
        
    
    @agent
    def hunter_agent___human_review_coordinator(self) -> Agent:
        
        
        return Agent(
            config=self.agents_config["hunter_agent___human_review_coordinator"],
            
            
            tools=[],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                
                
            ),
            
        )
        
    
    @agent
    def compliance_monitor___ethics_auditor(self) -> Agent:
        
        
        return Agent(
            config=self.agents_config["compliance_monitor___ethics_auditor"],
            
            
            tools=[],
            reasoning=False,
            max_reasoning_attempts=None,
            inject_date=True,
            allow_delegation=False,
            max_iter=25,
            max_rpm=None,
            
            
            max_execution_time=None,
            llm=LLM(
                model="openai/gpt-4o-mini",
                
                
            ),
            
        )
        
    

    
    @task
    def financial_literacy_and_early_warning(self) -> Task:
        return Task(
            config=self.tasks_config["financial_literacy_and_early_warning"],
            markdown=False,
            
            
        )
    
    @task
    def ethical_loan_assessment(self) -> Task:
        return Task(
            config=self.tasks_config["ethical_loan_assessment"],
            markdown=False,
            
            
        )
    
    @task
    def human_review_coordination(self) -> Task:
        return Task(
            config=self.tasks_config["human_review_coordination"],
            markdown=False,
            
            
        )
    
    @task
    def continuous_compliance_monitoring(self) -> Task:
        return Task(
            config=self.tasks_config["continuous_compliance_monitoring"],
            markdown=False,
            
            
        )
    

    @crew
    def crew(self) -> Crew:
        """Creates the UjimaAiGovernanceEthicalSaccoLendingSystem crew"""

        return Crew(
            agents=self.agents,  # Automatically created by the @agent decorator
            tasks=self.tasks,  # Automatically created by the @task decorator
            process=Process.sequential,
            verbose=True,

            chat_llm=LLM(model="openai/gpt-4o-mini"),
        )


