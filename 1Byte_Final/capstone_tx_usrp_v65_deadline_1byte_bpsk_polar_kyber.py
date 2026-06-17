#!/usr/bin/env python3
# -*- coding: utf-8 -*-

#
# SPDX-License-Identifier: GPL-3.0
#
# GNU Radio Python Flow Graph
# Title: Capstone FINAL TX - BPSK Polar Kyber OFDM
# Author: Kelompok 44
# Description: BPSK+Polar(32,8)+Kyber subcarrier scrambling OFDM TX, 1-byte repeated payload.
# GNU Radio version: 3.10.9.2

from PyQt5 import Qt
from gnuradio import qtgui
from gnuradio import blocks
import pmt
from gnuradio import gr
from gnuradio.filter import firdes
from gnuradio.fft import window
import sys
import signal
from PyQt5 import Qt
from argparse import ArgumentParser
from gnuradio.eng_arg import eng_float, intx
from gnuradio import eng_notation
from gnuradio import uhd
import time
import capstone_tx_usrp_v65_deadline_1byte_bpsk_polar_kyber_epy_add_cp_v18 as epy_add_cp_v18  # embedded python block
import capstone_tx_usrp_v65_deadline_1byte_bpsk_polar_kyber_epy_bits_to_bpsk_v19 as epy_bits_to_bpsk_v19  # embedded python block
import capstone_tx_usrp_v65_deadline_1byte_bpsk_polar_kyber_epy_byte_polar_encode_v62 as epy_byte_polar_encode_v62  # embedded python block
import capstone_tx_usrp_v65_deadline_1byte_bpsk_polar_kyber_epy_bytes_to_bits_tx as epy_bytes_to_bits_tx  # embedded python block
import capstone_tx_usrp_v65_deadline_1byte_bpsk_polar_kyber_epy_ifft64_v18 as epy_ifft64_v18  # embedded python block
import capstone_tx_usrp_v65_deadline_1byte_bpsk_polar_kyber_epy_ofdm_carrier_allocator_v18 as epy_ofdm_carrier_allocator_v18  # embedded python block
import capstone_tx_usrp_v65_deadline_1byte_bpsk_polar_kyber_epy_oqs_v18_scrambler as epy_oqs_v18_scrambler  # embedded python block
import capstone_tx_usrp_v65_deadline_1byte_bpsk_polar_kyber_epy_pad48_v19 as epy_pad48_v19  # embedded python block
import capstone_tx_usrp_v65_deadline_1byte_bpsk_polar_kyber_epy_papr_compare_tx as epy_papr_compare_tx  # embedded python block
import capstone_tx_usrp_v65_deadline_1byte_bpsk_polar_kyber_epy_tx_true_preamble_insert_v36 as epy_tx_true_preamble_insert_v36  # embedded python block
import sip



class capstone_tx_usrp_v65_deadline_1byte_bpsk_polar_kyber(gr.top_block, Qt.QWidget):

    def __init__(self):
        gr.top_block.__init__(self, "Capstone FINAL TX - BPSK Polar Kyber OFDM", catch_exceptions=True)
        Qt.QWidget.__init__(self)
        self.setWindowTitle("Capstone FINAL TX - BPSK Polar Kyber OFDM")
        qtgui.util.check_set_qss()
        try:
            self.setWindowIcon(Qt.QIcon.fromTheme('gnuradio-grc'))
        except BaseException as exc:
            print(f"Qt GUI: Could not set Icon: {str(exc)}", file=sys.stderr)
        self.top_scroll_layout = Qt.QVBoxLayout()
        self.setLayout(self.top_scroll_layout)
        self.top_scroll = Qt.QScrollArea()
        self.top_scroll.setFrameStyle(Qt.QFrame.NoFrame)
        self.top_scroll_layout.addWidget(self.top_scroll)
        self.top_scroll.setWidgetResizable(True)
        self.top_widget = Qt.QWidget()
        self.top_scroll.setWidget(self.top_widget)
        self.top_layout = Qt.QVBoxLayout(self.top_widget)
        self.top_grid_layout = Qt.QGridLayout()
        self.top_layout.addLayout(self.top_grid_layout)

        self.settings = Qt.QSettings("GNU Radio", "capstone_tx_usrp_v65_deadline_1byte_bpsk_polar_kyber")

        try:
            geometry = self.settings.value("geometry")
            if geometry:
                self.restoreGeometry(geometry)
        except BaseException as exc:
            print(f"Qt GUI: Could not restore geometry: {str(exc)}", file=sys.stderr)

        ##################################################
        # Variables
        ##################################################
        self.samp_rate = samp_rate = 100000
        self.waveform_rate = waveform_rate = samp_rate
        self.tx_gain = tx_gain = 8
        self.tx_bw = tx_bw = samp_rate
        self.tx_bits = tx_bits = 48
        self.tx_antenna = tx_antenna = 'TX/RX'
        self.session_json = session_json = 'kyber_ofdm_session_usrp.json'
        self.preamble_stride_syms = preamble_stride_syms = 8
        self.preamble_scale = preamble_scale = 1.80
        self.preamble_repeat = preamble_repeat = 8
        self.polar_n = polar_n = 32
        self.payload_len = payload_len = 8
        self.output_payload_file = output_payload_file = 'payload_rx_output_v62_1byte_valid_only.bin'
        self.n_subcarriers = n_subcarriers = 48
        self.input_payload_file = input_payload_file = 'payload_samples/sample_text_payload_v62_1byte.txt'
        self.fft_len = fft_len = 64
        self.device_addr = device_addr = "addr=192.168.10.5"
        self.data_carriers = data_carriers = [-26,-25,-24,-23,-22,-20,-19,-18,-17,-16,-15,-14,-13,-12,-11,-10,-9,-8,-6,-5,-4,-3,-2,-1,1,2,3,4,5,6,8,9,10,11,12,13,14,15,16,17,18,19,20,22,23,24,25,26]
        self.crc_len = crc_len = 8
        self.cp_len = cp_len = 16
        self.center_freq = center_freq = 915e6

        ##################################################
        # Blocks
        ##################################################

        self.uhd_usrp_sink_0 = uhd.usrp_sink(
            ",".join((device_addr, "")),
            uhd.stream_args(
                cpu_format="fc32",
                otw_format="sc16",
                args='',
                channels=list(range(0,1)),
            ),
            "",
        )
        self.uhd_usrp_sink_0.set_samp_rate(samp_rate)
        # No synchronization enforced.

        self.uhd_usrp_sink_0.set_center_freq(center_freq, 0)
        self.uhd_usrp_sink_0.set_antenna(tx_antenna, 0)
        self.uhd_usrp_sink_0.set_bandwidth(tx_bw, 0)
        self.uhd_usrp_sink_0.set_gain(tx_gain, 0)
        self.qtgui_time_sink_waveform_tx = qtgui.time_sink_c(
            128, #size
            waveform_rate, #samp_rate
            'TX Real OFDM Waveform to USRP', #name
            1, #number of inputs
            None # parent
        )
        self.qtgui_time_sink_waveform_tx.set_update_time(0.02)
        self.qtgui_time_sink_waveform_tx.set_y_axis(-1, 1)

        self.qtgui_time_sink_waveform_tx.set_y_label('Amplitude', "")

        self.qtgui_time_sink_waveform_tx.enable_tags(True)
        self.qtgui_time_sink_waveform_tx.set_trigger_mode(qtgui.TRIG_MODE_FREE, qtgui.TRIG_SLOPE_POS, 0.0, 0, 0, "")
        self.qtgui_time_sink_waveform_tx.enable_autoscale(False)
        self.qtgui_time_sink_waveform_tx.enable_grid(True)
        self.qtgui_time_sink_waveform_tx.enable_axis_labels(True)
        self.qtgui_time_sink_waveform_tx.enable_control_panel(False)
        self.qtgui_time_sink_waveform_tx.enable_stem_plot(False)


        labels = ['TX waveform', '', 'Signal 3', 'Signal 4', 'Signal 5',
            'Signal 6', 'Signal 7', 'Signal 8', 'Signal 9', 'Signal 10']
        widths = [1, 1, 1, 1, 1,
            1, 1, 1, 1, 1]
        colors = ['blue', 'red', 'green', 'black', 'cyan',
            'magenta', 'yellow', 'dark red', 'dark green', 'dark blue']
        alphas = [1.0, 1.0, 1.0, 1.0, 1.0,
            1.0, 1.0, 1.0, 1.0, 1.0]
        styles = [1, 1, 1, 1, 1,
            1, 1, 1, 1, 1]
        markers = [-1, -1, -1, -1, -1,
            -1, -1, -1, -1, -1]


        for i in range(2):
            if len(labels[i]) == 0:
                if (i % 2 == 0):
                    self.qtgui_time_sink_waveform_tx.set_line_label(i, "Re{{Data {0}}}".format(i/2))
                else:
                    self.qtgui_time_sink_waveform_tx.set_line_label(i, "Im{{Data {0}}}".format(i/2))
            else:
                self.qtgui_time_sink_waveform_tx.set_line_label(i, labels[i])
            self.qtgui_time_sink_waveform_tx.set_line_width(i, widths[i])
            self.qtgui_time_sink_waveform_tx.set_line_color(i, colors[i])
            self.qtgui_time_sink_waveform_tx.set_line_style(i, styles[i])
            self.qtgui_time_sink_waveform_tx.set_line_marker(i, markers[i])
            self.qtgui_time_sink_waveform_tx.set_line_alpha(i, alphas[i])

        self._qtgui_time_sink_waveform_tx_win = sip.wrapinstance(self.qtgui_time_sink_waveform_tx.qwidget(), Qt.QWidget)
        self.top_grid_layout.addWidget(self._qtgui_time_sink_waveform_tx_win, 1, 0, 1, 1)
        for r in range(1, 2):
            self.top_grid_layout.setRowStretch(r, 1)
        for c in range(0, 1):
            self.top_grid_layout.setColumnStretch(c, 1)
        self.qtgui_time_sink_subcarriers_tx = qtgui.time_sink_f(
            128, #size
            samp_rate, #samp_rate
            'KYBER Proof: TX Original vs Scrambled Subcarriers', #name
            2, #number of inputs
            None # parent
        )
        self.qtgui_time_sink_subcarriers_tx.set_update_time(0.02)
        self.qtgui_time_sink_subcarriers_tx.set_y_axis(-1, 1)

        self.qtgui_time_sink_subcarriers_tx.set_y_label('Amplitude', "")

        self.qtgui_time_sink_subcarriers_tx.enable_tags(True)
        self.qtgui_time_sink_subcarriers_tx.set_trigger_mode(qtgui.TRIG_MODE_FREE, qtgui.TRIG_SLOPE_POS, 0.0, 0, 0, "")
        self.qtgui_time_sink_subcarriers_tx.enable_autoscale(True)
        self.qtgui_time_sink_subcarriers_tx.enable_grid(True)
        self.qtgui_time_sink_subcarriers_tx.enable_axis_labels(True)
        self.qtgui_time_sink_subcarriers_tx.enable_control_panel(False)
        self.qtgui_time_sink_subcarriers_tx.enable_stem_plot(False)


        labels = ['Original logical carriers', 'Kyber/OQS scrambled physical carriers', 'Restored (logical order)', 'Signal 4', 'Signal 5',
            'Signal 6', 'Signal 7', 'Signal 8', 'Signal 9', 'Signal 10']
        widths = [1, 1, 1, 1, 1,
            1, 1, 1, 1, 1]
        colors = ['blue', 'red', 'green', 'black', 'cyan',
            'magenta', 'yellow', 'dark red', 'dark green', 'dark blue']
        alphas = [1.0, 1.0, 1.0, 1.0, 1.0,
            1.0, 1.0, 1.0, 1.0, 1.0]
        styles = [1, 1, 1, 1, 1,
            1, 1, 1, 1, 1]
        markers = [-1, -1, -1, -1, -1,
            -1, -1, -1, -1, -1]


        for i in range(2):
            if len(labels[i]) == 0:
                self.qtgui_time_sink_subcarriers_tx.set_line_label(i, "Data {0}".format(i))
            else:
                self.qtgui_time_sink_subcarriers_tx.set_line_label(i, labels[i])
            self.qtgui_time_sink_subcarriers_tx.set_line_width(i, widths[i])
            self.qtgui_time_sink_subcarriers_tx.set_line_color(i, colors[i])
            self.qtgui_time_sink_subcarriers_tx.set_line_style(i, styles[i])
            self.qtgui_time_sink_subcarriers_tx.set_line_marker(i, markers[i])
            self.qtgui_time_sink_subcarriers_tx.set_line_alpha(i, alphas[i])

        self._qtgui_time_sink_subcarriers_tx_win = sip.wrapinstance(self.qtgui_time_sink_subcarriers_tx.qwidget(), Qt.QWidget)
        self.top_grid_layout.addWidget(self._qtgui_time_sink_subcarriers_tx_win, 0, 0, 1, 1)
        for r in range(0, 1):
            self.top_grid_layout.setRowStretch(r, 1)
        for c in range(0, 1):
            self.top_grid_layout.setColumnStretch(c, 1)
        self.qtgui_time_sink_papr_tx = qtgui.time_sink_f(
            128, #size
            samp_rate/(fft_len+cp_len), #samp_rate
            'TX PAPR Comparison: Uncoded OFDM vs Polar-coded OFDM', #name
            2, #number of inputs
            None # parent
        )
        self.qtgui_time_sink_papr_tx.set_update_time(0.05)
        self.qtgui_time_sink_papr_tx.set_y_axis(0, 15)

        self.qtgui_time_sink_papr_tx.set_y_label('PAPR', 'dB')

        self.qtgui_time_sink_papr_tx.enable_tags(True)
        self.qtgui_time_sink_papr_tx.set_trigger_mode(qtgui.TRIG_MODE_FREE, qtgui.TRIG_SLOPE_POS, 0.0, 0, 0, "")
        self.qtgui_time_sink_papr_tx.enable_autoscale(False)
        self.qtgui_time_sink_papr_tx.enable_grid(True)
        self.qtgui_time_sink_papr_tx.enable_axis_labels(True)
        self.qtgui_time_sink_papr_tx.enable_control_panel(False)
        self.qtgui_time_sink_papr_tx.enable_stem_plot(False)


        labels = ['Polar-coded OFDM PAPR', 'Uncoded OFDM PAPR reference', 'Signal 3', 'Signal 4', 'Signal 5',
            'Signal 6', 'Signal 7', 'Signal 8', 'Signal 9', 'Signal 10']
        widths = [1, 1, 1, 1, 1,
            1, 1, 1, 1, 1]
        colors = ['blue', 'red', 'green', 'black', 'cyan',
            'magenta', 'yellow', 'dark red', 'dark green', 'dark blue']
        alphas = [1.0, 1.0, 1.0, 1.0, 1.0,
            1.0, 1.0, 1.0, 1.0, 1.0]
        styles = [1, 1, 1, 1, 1,
            1, 1, 1, 1, 1]
        markers = [-1, -1, -1, -1, -1,
            -1, -1, -1, -1, -1]


        for i in range(2):
            if len(labels[i]) == 0:
                self.qtgui_time_sink_papr_tx.set_line_label(i, "Data {0}".format(i))
            else:
                self.qtgui_time_sink_papr_tx.set_line_label(i, labels[i])
            self.qtgui_time_sink_papr_tx.set_line_width(i, widths[i])
            self.qtgui_time_sink_papr_tx.set_line_color(i, colors[i])
            self.qtgui_time_sink_papr_tx.set_line_style(i, styles[i])
            self.qtgui_time_sink_papr_tx.set_line_marker(i, markers[i])
            self.qtgui_time_sink_papr_tx.set_line_alpha(i, alphas[i])

        self._qtgui_time_sink_papr_tx_win = sip.wrapinstance(self.qtgui_time_sink_papr_tx.qwidget(), Qt.QWidget)
        self.top_grid_layout.addWidget(self._qtgui_time_sink_papr_tx_win, 0, 2, 1, 1)
        for r in range(0, 1):
            self.top_grid_layout.setRowStretch(r, 1)
        for c in range(2, 3):
            self.top_grid_layout.setColumnStretch(c, 1)
        self.qtgui_time_sink_bpsk_tx = qtgui.time_sink_c(
            128, #size
            samp_rate, #samp_rate
            'TX BPSK Symbol Levels before Kyber Scrambling', #name
            1, #number of inputs
            None # parent
        )
        self.qtgui_time_sink_bpsk_tx.set_update_time(0.02)
        self.qtgui_time_sink_bpsk_tx.set_y_axis(-1.5, 1.5)

        self.qtgui_time_sink_bpsk_tx.set_y_label('Amplitude', "")

        self.qtgui_time_sink_bpsk_tx.enable_tags(True)
        self.qtgui_time_sink_bpsk_tx.set_trigger_mode(qtgui.TRIG_MODE_FREE, qtgui.TRIG_SLOPE_POS, 0.0, 0, 0, "")
        self.qtgui_time_sink_bpsk_tx.enable_autoscale(False)
        self.qtgui_time_sink_bpsk_tx.enable_grid(True)
        self.qtgui_time_sink_bpsk_tx.enable_axis_labels(True)
        self.qtgui_time_sink_bpsk_tx.enable_control_panel(False)
        self.qtgui_time_sink_bpsk_tx.enable_stem_plot(False)


        labels = ['TX BPSK I/Q symbols', '', 'Signal 3', 'Signal 4', 'Signal 5',
            'Signal 6', 'Signal 7', 'Signal 8', 'Signal 9', 'Signal 10']
        widths = [1, 1, 1, 1, 1,
            1, 1, 1, 1, 1]
        colors = ['blue', 'red', 'green', 'black', 'cyan',
            'magenta', 'yellow', 'dark red', 'dark green', 'dark blue']
        alphas = [1.0, 1.0, 1.0, 1.0, 1.0,
            1.0, 1.0, 1.0, 1.0, 1.0]
        styles = [1, 1, 1, 1, 1,
            1, 1, 1, 1, 1]
        markers = [-1, -1, -1, -1, -1,
            -1, -1, -1, -1, -1]


        for i in range(2):
            if len(labels[i]) == 0:
                if (i % 2 == 0):
                    self.qtgui_time_sink_bpsk_tx.set_line_label(i, "Re{{Data {0}}}".format(i/2))
                else:
                    self.qtgui_time_sink_bpsk_tx.set_line_label(i, "Im{{Data {0}}}".format(i/2))
            else:
                self.qtgui_time_sink_bpsk_tx.set_line_label(i, labels[i])
            self.qtgui_time_sink_bpsk_tx.set_line_width(i, widths[i])
            self.qtgui_time_sink_bpsk_tx.set_line_color(i, colors[i])
            self.qtgui_time_sink_bpsk_tx.set_line_style(i, styles[i])
            self.qtgui_time_sink_bpsk_tx.set_line_marker(i, markers[i])
            self.qtgui_time_sink_bpsk_tx.set_line_alpha(i, alphas[i])

        self._qtgui_time_sink_bpsk_tx_win = sip.wrapinstance(self.qtgui_time_sink_bpsk_tx.qwidget(), Qt.QWidget)
        self.top_grid_layout.addWidget(self._qtgui_time_sink_bpsk_tx_win, 0, 1, 1, 1)
        for r in range(0, 1):
            self.top_grid_layout.setRowStretch(r, 1)
        for c in range(1, 2):
            self.top_grid_layout.setColumnStretch(c, 1)
        self.qtgui_freq_sink_tx = qtgui.freq_sink_c(
            1024, #size
            window.WIN_BLACKMAN_hARRIS, #wintype
            0, #fc
            waveform_rate, #bw
            'TX Real OFDM Spectrum to USRP', #name
            1,
            None # parent
        )
        self.qtgui_freq_sink_tx.set_update_time(0.05)
        self.qtgui_freq_sink_tx.set_y_axis((-140), 10)
        self.qtgui_freq_sink_tx.set_y_label('Relative Gain', 'dB')
        self.qtgui_freq_sink_tx.set_trigger_mode(qtgui.TRIG_MODE_FREE, 0.0, 0, "")
        self.qtgui_freq_sink_tx.enable_autoscale(True)
        self.qtgui_freq_sink_tx.enable_grid(True)
        self.qtgui_freq_sink_tx.set_fft_average(0.2)
        self.qtgui_freq_sink_tx.enable_axis_labels(True)
        self.qtgui_freq_sink_tx.enable_control_panel(False)
        self.qtgui_freq_sink_tx.set_fft_window_normalized(False)



        labels = ['TX waveform', '', '', '', '',
            '', '', '', '', '']
        widths = [1, 1, 1, 1, 1,
            1, 1, 1, 1, 1]
        colors = ["blue", "red", "green", "black", "cyan",
            "magenta", "yellow", "dark red", "dark green", "dark blue"]
        alphas = [1.0, 1.0, 1.0, 1.0, 1.0,
            1.0, 1.0, 1.0, 1.0, 1.0]

        for i in range(1):
            if len(labels[i]) == 0:
                self.qtgui_freq_sink_tx.set_line_label(i, "Data {0}".format(i))
            else:
                self.qtgui_freq_sink_tx.set_line_label(i, labels[i])
            self.qtgui_freq_sink_tx.set_line_width(i, widths[i])
            self.qtgui_freq_sink_tx.set_line_color(i, colors[i])
            self.qtgui_freq_sink_tx.set_line_alpha(i, alphas[i])

        self._qtgui_freq_sink_tx_win = sip.wrapinstance(self.qtgui_freq_sink_tx.qwidget(), Qt.QWidget)
        self.top_grid_layout.addWidget(self._qtgui_freq_sink_tx_win, 1, 1, 1, 2)
        for r in range(1, 2):
            self.top_grid_layout.setRowStretch(r, 1)
        for c in range(1, 3):
            self.top_grid_layout.setColumnStretch(c, 1)
        self.epy_tx_true_preamble_insert_v36 = epy_tx_true_preamble_insert_v36.blk(fft_len=fft_len, cp_len=cp_len, preamble_stride_syms=preamble_stride_syms, preamble_repeat=preamble_repeat, preamble_scale=preamble_scale, data_carriers=data_carriers)
        self.epy_papr_compare_tx = epy_papr_compare_tx.blk(vector_len=(fft_len+cp_len), input_payload_file=input_payload_file, session_json=session_json, fft_len=fft_len, cp_len=cp_len, tx_bits=tx_bits, data_carriers=data_carriers)
        self.epy_pad48_v19 = epy_pad48_v19.blk(polar_n=polar_n, tx_bits=tx_bits)
        self.epy_oqs_v18_scrambler = epy_oqs_v18_scrambler.blk(n_subcarriers=n_subcarriers, session_json=session_json)
        self.epy_ofdm_carrier_allocator_v18 = epy_ofdm_carrier_allocator_v18.blk(fft_len=fft_len, data_carriers=data_carriers)
        self.epy_ifft64_v18 = epy_ifft64_v18.blk(fft_len=fft_len)
        self.epy_bytes_to_bits_tx = epy_bytes_to_bits_tx.blk()
        self.epy_byte_polar_encode_v62 = epy_byte_polar_encode_v62.blk(payload_len=payload_len, seq_mod=16, polar_n=polar_n, info_len=8)
        self.epy_bits_to_bpsk_v19 = epy_bits_to_bpsk_v19.blk(tx_bits=tx_bits)
        self.epy_add_cp_v18 = epy_add_cp_v18.blk(fft_len=fft_len, cp_len=cp_len)
        self.blocks_vector_to_stream_txwave = blocks.vector_to_stream(gr.sizeof_gr_complex*1, ((fft_len+cp_len)))
        self.blocks_vector_to_stream_scrambled = blocks.vector_to_stream(gr.sizeof_gr_complex*1, tx_bits)
        self.blocks_vector_to_stream_original = blocks.vector_to_stream(gr.sizeof_gr_complex*1, tx_bits)
        self.blocks_stream_to_vector_payload = blocks.stream_to_vector(gr.sizeof_char*1, payload_len)
        self.blocks_file_source_payload_tx = blocks.file_source(gr.sizeof_char*1, '/home/adnan-musthafa/Downloads/capstone_FINAL_STABLE_PAPR_COMPARE_GRC/capstone_FINAL_STABLE_USED_ONLY/payload_samples/capstone_input.txt', True, 0, 0)
        self.blocks_file_source_payload_tx.set_begin_tag(pmt.PMT_NIL)
        self.blocks_complex_to_real_scrambled = blocks.complex_to_real(1)
        self.blocks_complex_to_real_original = blocks.complex_to_real(1)


        ##################################################
        # Connections
        ##################################################
        self.connect((self.blocks_complex_to_real_original, 0), (self.qtgui_time_sink_subcarriers_tx, 0))
        self.connect((self.blocks_complex_to_real_scrambled, 0), (self.qtgui_time_sink_subcarriers_tx, 1))
        self.connect((self.blocks_file_source_payload_tx, 0), (self.epy_bytes_to_bits_tx, 0))
        self.connect((self.blocks_stream_to_vector_payload, 0), (self.epy_byte_polar_encode_v62, 0))
        self.connect((self.blocks_vector_to_stream_original, 0), (self.blocks_complex_to_real_original, 0))
        self.connect((self.blocks_vector_to_stream_original, 0), (self.qtgui_time_sink_bpsk_tx, 0))
        self.connect((self.blocks_vector_to_stream_scrambled, 0), (self.blocks_complex_to_real_scrambled, 0))
        self.connect((self.blocks_vector_to_stream_txwave, 0), (self.epy_tx_true_preamble_insert_v36, 0))
        self.connect((self.epy_add_cp_v18, 0), (self.blocks_vector_to_stream_txwave, 0))
        self.connect((self.epy_add_cp_v18, 0), (self.epy_papr_compare_tx, 0))
        self.connect((self.epy_bits_to_bpsk_v19, 0), (self.blocks_vector_to_stream_original, 0))
        self.connect((self.epy_bits_to_bpsk_v19, 0), (self.epy_oqs_v18_scrambler, 0))
        self.connect((self.epy_byte_polar_encode_v62, 0), (self.epy_pad48_v19, 0))
        self.connect((self.epy_bytes_to_bits_tx, 0), (self.blocks_stream_to_vector_payload, 0))
        self.connect((self.epy_ifft64_v18, 0), (self.epy_add_cp_v18, 0))
        self.connect((self.epy_ofdm_carrier_allocator_v18, 0), (self.epy_ifft64_v18, 0))
        self.connect((self.epy_oqs_v18_scrambler, 0), (self.blocks_vector_to_stream_scrambled, 0))
        self.connect((self.epy_oqs_v18_scrambler, 0), (self.epy_ofdm_carrier_allocator_v18, 0))
        self.connect((self.epy_pad48_v19, 0), (self.epy_bits_to_bpsk_v19, 0))
        self.connect((self.epy_papr_compare_tx, 0), (self.qtgui_time_sink_papr_tx, 0))
        self.connect((self.epy_papr_compare_tx, 1), (self.qtgui_time_sink_papr_tx, 1))
        self.connect((self.epy_tx_true_preamble_insert_v36, 0), (self.qtgui_freq_sink_tx, 0))
        self.connect((self.epy_tx_true_preamble_insert_v36, 0), (self.qtgui_time_sink_waveform_tx, 0))
        self.connect((self.epy_tx_true_preamble_insert_v36, 0), (self.uhd_usrp_sink_0, 0))


    def closeEvent(self, event):
        self.settings = Qt.QSettings("GNU Radio", "capstone_tx_usrp_v65_deadline_1byte_bpsk_polar_kyber")
        self.settings.setValue("geometry", self.saveGeometry())
        self.stop()
        self.wait()

        event.accept()

    def get_samp_rate(self):
        return self.samp_rate

    def set_samp_rate(self, samp_rate):
        self.samp_rate = samp_rate
        self.set_tx_bw(self.samp_rate)
        self.set_waveform_rate(self.samp_rate)
        self.qtgui_time_sink_bpsk_tx.set_samp_rate(self.samp_rate)
        self.qtgui_time_sink_papr_tx.set_samp_rate(self.samp_rate/(self.fft_len+self.cp_len))
        self.qtgui_time_sink_subcarriers_tx.set_samp_rate(self.samp_rate)
        self.uhd_usrp_sink_0.set_samp_rate(self.samp_rate)

    def get_waveform_rate(self):
        return self.waveform_rate

    def set_waveform_rate(self, waveform_rate):
        self.waveform_rate = waveform_rate
        self.qtgui_freq_sink_tx.set_frequency_range(0, self.waveform_rate)
        self.qtgui_time_sink_waveform_tx.set_samp_rate(self.waveform_rate)

    def get_tx_gain(self):
        return self.tx_gain

    def set_tx_gain(self, tx_gain):
        self.tx_gain = tx_gain
        self.uhd_usrp_sink_0.set_gain(self.tx_gain, 0)

    def get_tx_bw(self):
        return self.tx_bw

    def set_tx_bw(self, tx_bw):
        self.tx_bw = tx_bw
        self.uhd_usrp_sink_0.set_bandwidth(self.tx_bw, 0)

    def get_tx_bits(self):
        return self.tx_bits

    def set_tx_bits(self, tx_bits):
        self.tx_bits = tx_bits
        self.epy_bits_to_bpsk_v19.tx_bits = self.tx_bits
        self.epy_pad48_v19.tx_bits = self.tx_bits
        self.epy_papr_compare_tx.tx_bits = self.tx_bits

    def get_tx_antenna(self):
        return self.tx_antenna

    def set_tx_antenna(self, tx_antenna):
        self.tx_antenna = tx_antenna
        self.uhd_usrp_sink_0.set_antenna(self.tx_antenna, 0)

    def get_session_json(self):
        return self.session_json

    def set_session_json(self, session_json):
        self.session_json = session_json
        self.epy_oqs_v18_scrambler.session_json = self.session_json
        self.epy_papr_compare_tx.session_json = self.session_json

    def get_preamble_stride_syms(self):
        return self.preamble_stride_syms

    def set_preamble_stride_syms(self, preamble_stride_syms):
        self.preamble_stride_syms = preamble_stride_syms
        self.epy_tx_true_preamble_insert_v36.preamble_stride_syms = self.preamble_stride_syms

    def get_preamble_scale(self):
        return self.preamble_scale

    def set_preamble_scale(self, preamble_scale):
        self.preamble_scale = preamble_scale
        self.epy_tx_true_preamble_insert_v36.preamble_scale = self.preamble_scale

    def get_preamble_repeat(self):
        return self.preamble_repeat

    def set_preamble_repeat(self, preamble_repeat):
        self.preamble_repeat = preamble_repeat
        self.epy_tx_true_preamble_insert_v36.preamble_repeat = self.preamble_repeat

    def get_polar_n(self):
        return self.polar_n

    def set_polar_n(self, polar_n):
        self.polar_n = polar_n
        self.epy_byte_polar_encode_v62.polar_n = self.polar_n
        self.epy_pad48_v19.polar_n = self.polar_n

    def get_payload_len(self):
        return self.payload_len

    def set_payload_len(self, payload_len):
        self.payload_len = payload_len
        self.epy_byte_polar_encode_v62.payload_len = self.payload_len

    def get_output_payload_file(self):
        return self.output_payload_file

    def set_output_payload_file(self, output_payload_file):
        self.output_payload_file = output_payload_file

    def get_n_subcarriers(self):
        return self.n_subcarriers

    def set_n_subcarriers(self, n_subcarriers):
        self.n_subcarriers = n_subcarriers
        self.epy_oqs_v18_scrambler.n_subcarriers = self.n_subcarriers

    def get_input_payload_file(self):
        return self.input_payload_file

    def set_input_payload_file(self, input_payload_file):
        self.input_payload_file = input_payload_file
        self.epy_papr_compare_tx.input_payload_file = self.input_payload_file

    def get_fft_len(self):
        return self.fft_len

    def set_fft_len(self, fft_len):
        self.fft_len = fft_len
        self.epy_add_cp_v18.fft_len = self.fft_len
        self.epy_ifft64_v18.fft_len = self.fft_len
        self.epy_ofdm_carrier_allocator_v18.fft_len = self.fft_len
        self.epy_papr_compare_tx.fft_len = self.fft_len
        self.epy_papr_compare_tx.vector_len = (self.fft_len+self.cp_len)
        self.epy_tx_true_preamble_insert_v36.fft_len = self.fft_len
        self.qtgui_time_sink_papr_tx.set_samp_rate(self.samp_rate/(self.fft_len+self.cp_len))

    def get_device_addr(self):
        return self.device_addr

    def set_device_addr(self, device_addr):
        self.device_addr = device_addr

    def get_data_carriers(self):
        return self.data_carriers

    def set_data_carriers(self, data_carriers):
        self.data_carriers = data_carriers
        self.epy_ofdm_carrier_allocator_v18.data_carriers = self.data_carriers
        self.epy_papr_compare_tx.data_carriers = self.data_carriers
        self.epy_tx_true_preamble_insert_v36.data_carriers = self.data_carriers

    def get_crc_len(self):
        return self.crc_len

    def set_crc_len(self, crc_len):
        self.crc_len = crc_len

    def get_cp_len(self):
        return self.cp_len

    def set_cp_len(self, cp_len):
        self.cp_len = cp_len
        self.epy_add_cp_v18.cp_len = self.cp_len
        self.epy_papr_compare_tx.cp_len = self.cp_len
        self.epy_papr_compare_tx.vector_len = (self.fft_len+self.cp_len)
        self.epy_tx_true_preamble_insert_v36.cp_len = self.cp_len
        self.qtgui_time_sink_papr_tx.set_samp_rate(self.samp_rate/(self.fft_len+self.cp_len))

    def get_center_freq(self):
        return self.center_freq

    def set_center_freq(self, center_freq):
        self.center_freq = center_freq
        self.uhd_usrp_sink_0.set_center_freq(self.center_freq, 0)




def main(top_block_cls=capstone_tx_usrp_v65_deadline_1byte_bpsk_polar_kyber, options=None):

    qapp = Qt.QApplication(sys.argv)

    tb = top_block_cls()

    tb.start()

    tb.show()

    def sig_handler(sig=None, frame=None):
        tb.stop()
        tb.wait()

        Qt.QApplication.quit()

    signal.signal(signal.SIGINT, sig_handler)
    signal.signal(signal.SIGTERM, sig_handler)

    timer = Qt.QTimer()
    timer.start(500)
    timer.timeout.connect(lambda: None)

    qapp.exec_()

if __name__ == '__main__':
    main()
