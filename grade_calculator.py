{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 1,
   "id": "b22bb003-d764-445e-87f3-dce95511524e",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "📘 STUDENT GRADE CALCULATOR\n",
      "\n"
     ]
    },
    {
     "name": "stdin",
     "output_type": "stream",
     "text": [
      "Enter student name:  Aditya\n",
      "Enter marks (0-100):  95\n"
     ]
    },
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "\n",
      "📊 RESULT FOR ADITYA\n",
      "Marks: 95/100\n",
      "Grade: A\n",
      "Message: Excellent work! 🌟\n"
     ]
    }
   ],
   "source": [
    "# Student Grade Calculator\n",
    "# Week 2 - If-Else, Loops, Functions, Validation\n",
    "\n",
    "def calculate_grade(marks):\n",
    "    if marks >= 90:\n",
    "        return \"A\", \"Excellent work! 🌟\"\n",
    "    elif marks >= 80:\n",
    "        return \"B\", \"Very Good! Keep it up! 👍\"\n",
    "    elif marks >= 70:\n",
    "        return \"C\", \"Good effort! You can do better 🙂\"\n",
    "    elif marks >= 60:\n",
    "        return \"D\", \"Needs improvement. Keep practicing 💪\"\n",
    "    else:\n",
    "        return \"F\", \"Don't give up. Try again! 🔄\"\n",
    "\n",
    "\n",
    "print(\"📘 STUDENT GRADE CALCULATOR\\n\")\n",
    "\n",
    "name = input(\"Enter student name: \")\n",
    "\n",
    "while True:\n",
    "    marks = input(\"Enter marks (0-100): \")\n",
    "\n",
    "    if marks.isdigit():\n",
    "        marks = int(marks)\n",
    "        if 0 <= marks <= 100:\n",
    "            break\n",
    "        else:\n",
    "            print(\"❌ Marks must be between 0 and 100.\")\n",
    "    else:\n",
    "        print(\"❌ Please enter a valid number.\")\n",
    "\n",
    "grade, message = calculate_grade(marks)\n",
    "\n",
    "print(\"\\n📊 RESULT FOR\", name.upper())\n",
    "print(f\"Marks: {marks}/100\")\n",
    "print(f\"Grade: {grade}\")\n",
    "print(f\"Message: {message}\")\n"
   ]
  },
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "60563b9a-fa42-4e05-a67e-ed76a48adff4",
   "metadata": {},
   "outputs": [],
   "source": []
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python [conda env:base] *",
   "language": "python",
   "name": "conda-base-py"
  },
  "language_info": {
   "codemirror_mode": {
    "name": "ipython",
    "version": 3
   },
   "file_extension": ".py",
   "mimetype": "text/x-python",
   "name": "python",
   "nbconvert_exporter": "python",
   "pygments_lexer": "ipython3",
   "version": "3.13.5"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
