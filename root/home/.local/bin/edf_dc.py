#!/usr/bin/env python3

import sys
from decimal import Decimal

# GROUPごとの最終ミッション数
LAST_MISSION = {
    "st":  147,
    "dlc1": 19,
    "dlc2": 40,
}

# GROUP・MODEごとの難易度係数
DIFFICULTY = {
    "st": {
        "e":    (0.5, 1.5),
        "n":    (1.0, 2.4),
        "h":    (2.0, 6.0),
        "hdst": (7.0, 15.0),
        "inf":  (16.0, 28.0),
    },
    "dlc1": {
        "e":    (2.0, 2.5),
        "n":    (2.5, 3.0),
        "h":    (7.0, 9.0),
        "hdst": (15.0, 18.0),
        "inf":  (28.0, 31.0),
    },
    "dlc2": {
        "e":    (2.0, 2.5),
        "n":    (3.0, 4.0),
        "h":    (9.0, 11.0),
        "hdst": (18.0, 21.0),
        "inf":  (31.0, 35.0),
    },
}


def main():

    # コマンドライン引数を取得
    args = sys.argv[1:]

    # 引数の数をチェック
    if len(args) != 3:
        sys.exit(
            "Error: Exactly 3 arguments are required.\n"
            "Usage: python script.py GROUP MODE TARGET_MISSION"
        )

    # 引数を初期化
    group  = None
    mode   = None
    target = None

    # 引数を判定
    for arg in args:

        # GROUP判定
        if arg in LAST_MISSION:
            if group is not None:
                sys.exit("Error: GROUP specified multiple times")

            group = arg

        # MODE判定
        elif arg in DIFFICULTY["st"]:
            if mode is not None:
                sys.exit("Error: MODE specified multiple times")

            mode = arg

        # TARGET_MISSION判定
        else:
            if target is not None:
                sys.exit("Error: TARGET_MISSION specified multiple times")

            try:
                target = int(arg)
            except ValueError:
                sys.exit(f"Error: Invalid argument '{arg}'")

    # 必須引数のチェック
    if group is None:
        sys.exit("Error: GROUP is missing")

    if mode is None:
        sys.exit("Error: MODE is missing")

    if target is None:
        sys.exit("Error: TARGET_MISSION is missing")

    # ミッション数のチェック
    last_mission = LAST_MISSION[group]

    if not 1 <= target <= last_mission:
        sys.exit(
            f"Error: TARGET_MISSION must be between "
            f"1 and {last_mission} (got {target})"
        )

    # 難易度係数の範囲
    min_d, max_d = map(
        Decimal,
        map(str, DIFFICULTY[group][mode])
    )

    # 難易度係数の計算
    coefficient = (
        min_d + (max_d - min_d)
        * Decimal(target - 1)
        / Decimal(last_mission - 1)
    )

    # 小数点以下3桁に丸める
    coefficient = coefficient.quantize(Decimal("0.001"))

    # 出力
    print(f"・Mission_Pack   : {group}")
    print(f"・Mission_Number : {target}")
    print(f"・難易度係数     : {coefficient}")


if __name__ == "__main__":
    main()
