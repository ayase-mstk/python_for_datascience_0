def NULL_not_found(object: any) -> int:
    # 組み込み関数のみで呼び出し元の引数名を取得することは不可能
    # locals()やglobals()でも同じファイルの変数でないと取得できない

    if  (object is None or
        (isinstance(object, float) and object != object) or
        (isinstance(object, int) and object == 0) or
        (isinstance(object, str) and object == "") or 
        object is False):
        # float(nan)は!=で比較すると常にTrueである性質を利用する
        print(f"{str(object)} {type(object)}")
        return 0
    else:
        print("Type not found")
        return 1
