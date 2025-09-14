import pytest
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

from my_project1.cruise import CruiseControl, AdaptiveCruiseControl

def test_cruise_activate():
    cruise = CruiseControl()
    cruise.set_speed(100)
    assert cruise.is_active() == True
    assert cruise.speed == 100

def test_cruise_deactivate():
    cruise = CruiseControl()
    cruise.set_speed(100)
    cruise.deactivate()
    assert cruise.is_active() == False

def test_acc_activate():
    acc = AdaptiveCruiseControl()
    acc.set_speed(120)
    acc.safe_distance = 50
    acc.adjust_distance(30)
    assert acc.speed < 120
