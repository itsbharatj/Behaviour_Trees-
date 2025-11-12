'''
    A simple Behaviour tree implmentation with one sequence node and 4 child nodes. 
    All children return True after a delay of 1 second
    No child is ticked (executed) twice. 
'''
from time import sleep
from py_trees.behaviour import Behaviour
from py_trees.common import Status
from py_trees.composites import Sequence ## What is a sequence node? --> Decision Type Nodes which execute children sequentially
from py_trees import logging as log_tree

class Action(Behaviour): 
    def __init__(self,name): 
        super(Action,self).__init__(name)
    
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

        self.logger.debug(f"Action Initialized {self.name}")
    
    def update(self): 
        '''
            Core Functionality of the behaviour. Runs everytime the code is ticked.
        '''
        self.logger.debug(f"Action Update {self.name}")
        sleep(1)
        return Status.SUCCESS
    
    def terminate(self,new_status): 
        '''
            After the execution of the node
        ''' 
        self.logger.debug(f"Action::Terminate {self.name} to {new_status}")
    

class Condition(Behaviour): 
    def __init__(self,name): 
        super(Condition,self).__init__(name)

    def setup(self): 
        self.logger.debug(f"Condition::Setup for {self.name}")

    def initialise(self):
        self.logger.debug(f"Condition::Init for {self.name}")

    def update(self): 
        self.logger.debug(f"Condition::Update {self.name}")
        sleep(1)
        return Status.SUCCESS
    
    def terminate(self,new_status): 
        self.logger.debug(f"Terminated Successfully for Node {self.name}")
    
def bt_tree(): 
    root = Sequence(name="Sequence",memory=True)

    check_battery = Condition(name="Check_Battery")
    OpenGripper = Action(name="OpenGripper")
    ApproachObject = Action(name="ApproachObject")
    CloseGripper = Action(name="CloseGripper")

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
    tree.tick_once()

        
