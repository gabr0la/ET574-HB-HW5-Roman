# ET574 - Homework 5
# Wine Dataset Visualizer

import wx
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


class WineVisualizer(wx.Frame):

    def __init__(self):
        wx.Frame.__init__(
            self, None,
            title="Wine Dataset Visualizer",
            size=(450, 350)
        )

        panel = wx.Panel(self)

        title = wx.StaticText(
            panel, label="Wine Dataset Visualizer"
        )

        load_button = wx.Button(
            panel, label="Load Dataset"
        )

        graph_button = wx.Button(
            panel, label="Show Graph"
        )

        summary_button = wx.Button(
            panel, label="Show Summary"
        )

        self.message = wx.StaticText(
            panel, label="Welcome! Load the dataset first."
        )

        layout = wx.BoxSizer(wx.VERTICAL)

        layout.Add(title, 0, wx.ALL | wx.CENTER, 15)
        layout.Add(load_button, 0, wx.ALL | wx.CENTER, 10)
        layout.Add(graph_button, 0, wx.ALL | wx.CENTER, 10)
        layout.Add(summary_button, 0, wx.ALL | wx.CENTER, 10)
        layout.Add(self.message, 0, wx.ALL | wx.CENTER, 15)

        panel.SetSizer(layout)

        self.data = None

        load_button.Bind(wx.EVT_BUTTON, self.load_dataset)
        graph_button.Bind(wx.EVT_BUTTON, self.show_graph)
        summary_button.Bind(wx.EVT_BUTTON, self.show_summary)

        self.Centre()
        self.Show()


    def load_dataset(self, event):
        try:
            self.data = pd.read_csv("wine.csv", header=None)

            self.message.SetLabel(
                "Dataset loaded! Total rows: " + str(len(self.data))
        )

        except FileNotFoundError:
            self.data = None
            wx.MessageBox("Wine file not found!")

        except pd.errors.ParserError:
            self.data = None
            wx.MessageBox("There is a problem reading the CSV file!")

        except Exception as error:
            self.data = None
            wx.MessageBox("An error occurred: " + str(error))


    def show_summary(self, event):

        if self.data is None:
            wx.MessageBox("Please load the dataset first!")
            return

        alcohol = self.data[1]

        total = len(alcohol)
        average = alcohol.mean()
        lowest = alcohol.min()
        highest = alcohol.max()

        message = (
            "Total wines: " + str(total) +
            "\nAverage alcohol: " + str(round(average, 2)) +
            "\nLowest alcohol: " + str(lowest) +
            "\nHighest alcohol: " + str(highest)
        )

        wx.MessageBox(message, "Dataset Summary")

    def show_graph(self, event):

        if self.data is None:
            wx.MessageBox("Please load the dataset first!")
            return

        alcohol = np.array(self.data[1])

        plt.hist(alcohol, bins=10)
        plt.title("Wine Alcohol Distribution")
        plt.xlabel("Alcohol")
        plt.ylabel("Number of Wines")
        plt.show()

app = wx.App()
window = WineVisualizer()
app.MainLoop()
