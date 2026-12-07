package ar.edu.unrc.game2048;

import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.assertTrue;

class CellMergeWithPostconditionTest {

    @Test
    void mergeOchoConOchoViolaPostcondicion() {
        Cell cell = new Cell(8);      // constructor Cell(int)
        Cell other = new Cell(8);     // constructor Cell(int)
        Cell result = cell.mergeWith(other); // método mergeWith(Cell)

        boolean post = result != null
                && cell.getValue() == other.getValue()
                && (cell.getValue() == 2 || cell.getValue() == 4)
                && (result.getValue() == 4 || result.getValue() == 8)
                && cell.getValue() < result.getValue();

        assertTrue(post, "La postcondición debería cumplirse");
    }

    @Test
    void mergeDieciseisConDieciseisViolaPostcondicion() {
        Cell cell = new Cell(16);     // constructor Cell(int)
        Cell other = new Cell(16);    // constructor Cell(int)
        Cell result = cell.mergeWith(other); // método mergeWith(Cell)

        boolean post = result != null
                && cell.getValue() == other.getValue()
                && (cell.getValue() == 2 || cell.getValue() == 4)
                && (result.getValue() == 4 || result.getValue() == 8)
                && cell.getValue() < result.getValue();

        assertTrue(post, "La postcondición debería cumplirse");
    }
}
