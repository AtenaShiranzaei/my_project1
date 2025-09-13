import pytest
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '../src')))

from my_project1.brake import BrakeSystem


def test_initial_state():
    """بررسی وضعیت اولیه ترمز"""
    brake = BrakeSystem()
    assert brake.is_applied() == False

def test_apply_brake():
    """بررسی فعال شدن ترمز"""
    brake = BrakeSystem()
    brake.apply()
    assert brake.is_applied() == True

def test_release_brake():
    """بررسی آزاد شدن ترمز"""
    brake = BrakeSystem()
    brake.apply()        # اول ترمز فعال می‌کنیم
    brake.release()      # سپس آزاد می‌کنیم
    assert brake.is_applied() == False
