# -*- coding: utf-8 -*-
"""WoT Classic 0.8.2 — initial loader/configuration test.

Keep this file compatible with the Python 2.7 runtime used by the WoT mod
build workflow. Do not use f-strings, type annotations or Python-3-only APIs.
"""

from __future__ import print_function

import json
import os

TAG = '[WoTClassic082]'
CONFIG_PATH = os.path.join(
    'res_mods', 'configs', 'wot_classic_082', 'config.json'
)

_DEFAULT_CONFIG = {
    'enabled': True,
    'region': 'auto',
    'features': {
        'classic_garage': False,
        'classic_battle_hud': False,
        'classic_icons': False,
        'classic_sounds': False
    }
}

_CONFIG = dict(_DEFAULT_CONFIG)


def _log(message):
    """Write a short diagnostic line to the game's python.log."""
    try:
        print(TAG + ' ' + str(message))
    except Exception:
        # Logging must never prevent the client from starting.
        pass


def _write_default_config():
    folder = os.path.dirname(CONFIG_PATH)
    if not os.path.isdir(folder):
        os.makedirs(folder)

    with open(CONFIG_PATH, 'w') as config_file:
        json.dump(_DEFAULT_CONFIG, config_file, indent=4, sort_keys=True)


def _load_config():
    """Load user settings, preserving defaults for missing/invalid keys."""
    config = {
        'enabled': _DEFAULT_CONFIG['enabled'],
        'region': _DEFAULT_CONFIG['region'],
        'features': dict(_DEFAULT_CONFIG['features'])
    }

    if not os.path.isfile(CONFIG_PATH):
        _write_default_config()
        _log('created default config: ' + CONFIG_PATH)
        return config

    try:
        with open(CONFIG_PATH, 'r') as config_file:
            user_config = json.load(config_file)

        if not isinstance(user_config, dict):
            raise ValueError('config root must be a JSON object')

        if 'enabled' in user_config:
            config['enabled'] = bool(user_config['enabled'])

        region = user_config.get('region', 'auto')
        if region in ('auto', 'EU', 'NA'):
            config['region'] = region

        user_features = user_config.get('features', {})
        if isinstance(user_features, dict):
            for feature_name in config['features']:
                if feature_name in user_features:
                    config['features'][feature_name] = bool(
                        user_features[feature_name]
                    )

        _log('config loaded')
    except Exception as error:
        _log('config error; using defaults: ' + str(error))

    return config


def init():
    """Entry point called by the World of Tanks mod loader."""
    global _CONFIG

    try:
        _CONFIG = _load_config()
        if not _CONFIG.get('enabled', True):
            _log('mod disabled in config')
            return

        _log('loader test passed; region=' + _CONFIG.get('region', 'auto'))
        _log('visual features are not implemented yet')
    except Exception as error:
        _log('initialization failed: ' + str(error))


def fini():
    """Cleanup hook called by the mod loader when available."""
    _log('unloaded')
