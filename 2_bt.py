'''
    A simple Behaviour tree implmentation with one sequence node and 4 child nodes. 
    The children nodes return SUCCESS after a delay of 'n' number of ticks have been recorded.
    Q. If a Node is in the state RUNNING, when will it agian be executed?  
    No child is ticked (executed) twice. 
'''
from time import sleep
from py_trees.behaviour import Behaviour
from py_trees.common import Status
from py_trees.composites import Sequence ## What is a sequence node? --> Decision Type Nodes which execute children sequentially
from py_trees import logging as log_tree

class Action(Behaviour): 
    def __init__(self,name,max_executions): 
        super(Action,self).__init__(name)
        self.max_executions = max_executions
        self.current_executions = max_executions

    def setup(self): 
        '''
        One-time run. 
        Setup one time things and initilizations. 
        Delayed one-time initialisation that would otherwise interfere
        with offline rendering of this behaviour in a tree to dot graph
        or validation of the behaviour's configuration
        '''
        self.logger.debug(f"Action::Setup {self.name}")
    
    def initialise(self): 
        '''
        Minimal initialisation implementation.
 
        When is this called?
            If it is ticked again after it's termination 
            The first time the behaviour is ticked and anytime the
            status is not RUNNING thereafter. 
 
        What to do here?
            Any initialisation you need before putting your behaviour
            to work.
        '''
        self.current_executions = self.max_executions


        self.logger.debug(f"Action Initialized {self.name}")
        
    def update(self): 
        '''
            Core Functionality of the behaviour. Runs everytime the code is ticked.
        '''

        self.current_executions-=1 
        self.logger.debug(f"Update: {self.name}, Current Executions: {self.current_executions}")
        sleep(1)
        if not self.current_executions: 
            return Status.SUCCESS
        else: 
            return Status.RUNNING
    
    def terminate(self,new_status): 
        '''
            After the execution of the node
        ''' 
        self.logger.debug(f"Action::Terminate {self.name} to {new_status}")
    

class Condition(Behaviour): 
    def __init__(self,name,max_executions): 
        super(Condition,self).__init__(name)

        self.max_executions = max_executions
        self.current_executions = max_executions


    def setup(self): 
        self.logger.debug(f"Condition::Setup for {self.name}")

    def initialise(self):
        self.current_executions = self.max_executions
        self.logger.debug(f"Condition::Init for {self.name}")

    def update(self): 

        self.current_executions-=1
        self.logger.debug(f"Update: {self.name}, Current Executions: {self.current_executions}")
        sleep(1)
        if not self.current_executions: 
            return Status.SUCCESS
        else: 
            return Status.RUNNING
    
    def terminate(self,new_status): 
        self.logger.debug(f"Terminated Successfully for Node {self.name}")
    
def bt_tree(): 
    root = Sequence(name="Sequence",memory=True)

    check_battery = Condition(name="Check_Battery",max_executions=2)
    OpenGripper = Action(name="OpenGripper",max_executions=2)
    ApproachObject = Action(name="ApproachObject",max_executions=2)
    CloseGripper = Action(name="CloseGripper",max_executions=1)

    ## Define all the children: 
    root.add_children([
        check_battery,
        OpenGripper,
        ApproachObject,
        CloseGripper
    ])

    return root 


if __name__ == "__main__": 
    log_tree.level = log_tree.level.DEBUG
    tree = bt_tree()
    tree.setup_with_descendants()

    while tree.status == Status.RUNNING or tree.status == Status.INVALID: 
        tree.tick_once()

